from django.shortcuts import render

def main_page(request):
    return render(request, 'main_page.html')

def cet_page(request):
    return render(request, 'cet_page.html')

def sbme_page(request):
    return render(request, 'sbme_page.html')

def ste_page(request):
    return render(request, 'ste_page.html')

def husocom_page(request):
    return render(request, 'husocom_page.html')

def bsmt_page(request):
    return render(request, 'bsmt_page.html')

def ccje_page(request):
    return render(request, 'ccje_page.html')