import json

from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Max, Q
from django.http import HttpResponseBadRequest, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.views.decorators.http import require_GET, require_POST

from .forms import AdminChatReplyForm, ContactForm
from .models import (
    BlogPost,
    ChatMessage,
    Inquiry,
    PortfolioProject,
    Service,
    TeamMember,
)


def _get_chat_session_key(request):
    if not request.session.session_key:
        request.session.save()
    return request.session.session_key


def home(request):
    services = Service.objects.filter(is_active=True)[:6]
    featured_projects = PortfolioProject.objects.filter(is_featured=True)[:3]
    latest_posts = BlogPost.objects.filter(is_published=True)[:3]
    team = TeamMember.objects.all()[:3]
    contact_form = ContactForm()
    context = {
        'services': services,
        'featured_projects': featured_projects,
        'latest_posts': latest_posts,
        'team': team,
        'contact_form': contact_form,
        'page_title': 'Digital experiences that move your brand forward',
        'page_description': 'Ateeq World is a digital agency delivering high-impact video, web, and social experiences.',
    }
    return render(request, 'website/home.html', context)


def services_list(request):
    services = Service.objects.filter(is_active=True)
    context = {
        'services': services,
        'page_title': 'Services',
        'page_description': 'Strategic services designed to accelerate your brand across video, web, and social.',
    }
    return render(request, 'website/services.html', context)


def portfolio_list(request):
    projects = PortfolioProject.objects.select_related('service').all()
    context = {
        'projects': projects,
        'page_title': 'Portfolio',
        'page_description': 'Explore recent launches and campaigns delivered by the Ateeq World team.',
    }
    return render(request, 'website/portfolio.html', context)


def about(request):
    team = TeamMember.objects.all()
    services_count = Service.objects.filter(is_active=True).count()
    years_active = 5
    context = {
        'team': team,
        'services_count': services_count,
        'years_active': years_active,
        'page_title': 'About Ateeq World',
        'page_description': 'Meet the storytellers, designers, and strategists building memorable digital experiences.',
    }
    return render(request, 'website/about.html', context)


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Thank you! Our team will contact you shortly.')
            return redirect('website:contact')
    else:
        form = ContactForm()

    context = {
        'form': form,
        'page_title': 'Contact Ateeq World',
        'page_description': 'Start a project, request a quote, or ask a question—our team is here to help.',
    }
    return render(request, 'website/contact.html', context)


def blog_list(request):
    posts = BlogPost.objects.filter(is_published=True)
    query = request.GET.get('q')
    if query:
        posts = posts.filter(Q(title__icontains=query) | Q(content__icontains=query))
    context = {
        'posts': posts,
        'query': query or '',
        'page_title': 'Insights & Updates',
        'page_description': 'Marketing tactics, creative inspiration, and digital acceleration tips from our team.',
    }
    return render(request, 'website/blog_list.html', context)


def blog_detail(request, slug):
    post = get_object_or_404(BlogPost, slug=slug, is_published=True)
    related_posts = BlogPost.objects.filter(is_published=True).exclude(id=post.id)[:3]
    context = {
        'post': post,
        'related_posts': related_posts,
        'page_title': post.title,
        'page_description': post.excerpt,
    }
    return render(request, 'website/blog_detail.html', context)


@staff_member_required
def admin_dashboard(request):
    recent_inquiries = Inquiry.objects.order_by('-created_at')[:5]
    unread_inquiries = Inquiry.objects.filter(is_resolved=False).count()
    total_services = Service.objects.count()
    total_projects = PortfolioProject.objects.count()
    total_posts = BlogPost.objects.filter(is_published=True).count()
    open_chats = (
        ChatMessage.objects.filter(is_admin=False, is_read=False)
        .values('session_key')
        .annotate(last_message=Max('created_at'))
        .order_by('-last_message')
    )
    session_keys = [item['session_key'] for item in open_chats]
    latest_chat_messages = (
        ChatMessage.objects.filter(session_key__in=session_keys)
        .order_by('session_key', 'created_at')
    )
    grouped_chats = {}
    for message in latest_chat_messages:
        grouped_chats.setdefault(message.session_key, []).append(message)
    ordered_chats = {key: grouped_chats.get(key, []) for key in session_keys}
    context = {
        'recent_inquiries': recent_inquiries,
        'unread_inquiries': unread_inquiries,
        'total_services': total_services,
        'total_projects': total_projects,
        'total_posts': total_posts,
        'grouped_chats': ordered_chats,
        'page_title': 'Ateeq World Admin Dashboard',
    }
    return render(request, 'website/admin_dashboard.html', context)


@require_POST
def send_chat_message(request):
    session_key = _get_chat_session_key(request)
    try:
        data = request.POST or json.loads(request.body.decode('utf-8') or '{}')
    except json.JSONDecodeError:
        return HttpResponseBadRequest('Invalid payload')
    message = data.get('message', '').strip()
    name = data.get('name') or request.session.get('chat_name', '')
    email = data.get('email') or request.session.get('chat_email', '')

    if not message:
        return HttpResponseBadRequest('Message is required')

    if name:
        request.session['chat_name'] = name
    if email:
        request.session['chat_email'] = email

    ChatMessage.objects.create(
        session_key=session_key,
        name=name,
        email=email,
        message=message,
        is_admin=False,
        is_read=False,
    )
    return JsonResponse({'status': 'success'})


@require_GET
def fetch_chat_messages(request):
    session_key = _get_chat_session_key(request)
    messages_qs = ChatMessage.objects.filter(session_key=session_key)
    messages_qs.filter(is_admin=False, is_read=False).update(is_read=True)
    payload = [
        {
            'id': msg.id,
            'message': msg.message,
            'is_admin': msg.is_admin,
            'timestamp': timezone.localtime(msg.created_at).strftime('%H:%M'),
            'sender': 'Team Ateeq' if msg.is_admin else (msg.name or 'You'),
        }
        for msg in messages_qs
    ]
    return JsonResponse({'messages': payload})


@staff_member_required
@require_POST
def admin_send_chat_message(request, session_key):
    form = AdminChatReplyForm(request.POST)
    if form.is_valid():
        ChatMessage.objects.create(
            session_key=session_key,
            message=form.cleaned_data['message'],
            is_admin=True,
            is_read=True,
            name='Team Ateeq',
        )
        return redirect('website:admin_dashboard')
    messages.error(request, 'Unable to send message. Please try again.')
    return redirect('website:admin_dashboard')


@staff_member_required
@require_GET
def admin_fetch_chat_messages(request, session_key):
    messages_qs = ChatMessage.objects.filter(session_key=session_key)
    messages_qs.filter(is_admin=False, is_read=False).update(is_read=True)
    payload = [
        {
            'id': msg.id,
            'message': msg.message,
            'is_admin': msg.is_admin,
            'timestamp': timezone.localtime(msg.created_at).strftime('%Y-%m-%d %H:%M'),
            'name': msg.name or ('Team Ateeq' if msg.is_admin else 'Visitor'),
        }
        for msg in messages_qs
    ]
    return JsonResponse({'messages': payload})


def privacy_policy(request):
    return render(
        request,
        'website/privacy.html',
        {
            'page_title': 'Privacy & Security',
            'page_description': 'We keep client data safe and secure across every engagement.',
        },
    )
