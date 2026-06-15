from django.shortcuts import render

def quiz (request):
    return render (request, 'quiz.html')

def correcao(request):
    usuario = request.POST['usuario']
    pergunta = request.POST['pergunta']
    pergunta2 = request.POST['pergunta2']
    pergunta3 = request.POST['pergunta3']
    context = {
        'usuario': usuario,
        'pergunta': pergunta,
        'pergunta2': pergunta2,
        'pergunta3': pergunta3,
    
    }
    return render(request, 'correcao.html', context)