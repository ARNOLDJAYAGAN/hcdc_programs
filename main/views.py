from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required, user_passes_test

# ----- Group check functions -----


def is_cet(user):
    return user.groups.filter(name='CET').exists()


def is_sbme(user):
    return user.groups.filter(name='SBME').exists()


def is_ste(user):
    return user.groups.filter(name='STE').exists()


def is_husocom(user):
    return user.groups.filter(name='HUSOCOM').exists()


def is_bsmt(user):
    return user.groups.filter(name='BSMT').exists()


def is_ccje(user):
    return user.groups.filter(name='CCJE').exists()

# ----- Redirect user after login -----


@login_required
def login_redirect(request):
    if is_cet(request.user):
        return redirect('main:cet_page')
    elif is_sbme(request.user):
        return redirect('main:sbme_page')
    elif is_ste(request.user):
        return redirect('main:ste_page')
    elif is_husocom(request.user):
        return redirect('main:husocom_page')
    elif is_bsmt(request.user):
        return redirect('main:bsmt_page')
    elif is_ccje(request.user):
        return redirect('main:ccje_page')
    else:
        return redirect('account:login')  # fallback

# ----- Group-restricted pages -----


@login_required
@user_passes_test(is_cet)
def cet_page(request):
    return render(request, 'cet_page.html')


@login_required
@user_passes_test(is_sbme)
def sbme_page(request):
    return render(request, 'sbme_page.html')


@login_required
@user_passes_test(is_ste)
def ste_page(request):
    return render(request, 'ste_page.html')


@login_required
@user_passes_test(is_husocom)
def husocom_page(request):
    return render(request, 'husocom_page.html')


@login_required
@user_passes_test(is_bsmt)
def bsmt_page(request):
    return render(request, 'bsmt_page.html')


@login_required
@user_passes_test(is_ccje)
def ccje_page(request):
    return render(request, 'ccje_page.html')
