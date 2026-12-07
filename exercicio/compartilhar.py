import re
from urllib.parse import quote


def normalizar_telefone(telefone):
    """Devolve só dígitos com DDI 55, ou None se o número for inválido."""
    digitos = re.sub(r'\D', '', telefone or '')
    if len(digitos) in (10, 11):
        return '55' + digitos
    if len(digitos) in (12, 13) and digitos.startswith('55'):
        return digitos
    return None


def montar_mensagem(treino, exercicios):
    linhas = [
        f'Olá, {treino.aluno.nome}! Segue o seu treino:',
        '',
        f'*{treino.nome_treino}*',
        f'Período: {treino.data_inicio:%d/%m/%Y} a {treino.data_fim:%d/%m/%Y}',
        '',
    ]
    for item in exercicios:
        linhas.append(
            f'• {item.exercicio.nome}: {item.series}x{item.repeticoes}, '
            f'descanso {item.descanso} min, {item.peso_atual} kg'
        )
    linhas.append('')
    linhas.append('Bom treino! 💪')
    return '\n'.join(linhas)


def montar_link_whatsapp(treino, exercicios):
    numero = normalizar_telefone(treino.aluno.telefone)
    if not numero:
        return None
    return f'https://wa.me/{numero}?text={quote(montar_mensagem(treino, exercicios))}'