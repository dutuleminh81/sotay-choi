"""Hàm viết gọn nội dung bài học."""
def num(q, a, e='', tol=None):
    d = dict(t='num', q=q, a=a, e=e)
    if tol: d['tol'] = tol
    return d
def mc(q, c, a, e=''): return dict(t='mc', q=q, c=c, a=a, e=e)
def tf(q, a, e=''): return dict(t='tf', q=q, a=a, e=e)
def vd(q, a): return dict(q=q, a=a)
def box(s): return '<div class="box">' + s + '</div>'
def p(s): return '<p>' + s + '</p>'
def les(id, chap, title, model, goals, theory=(), mistakes=(), examples=(), ex=()):
    return dict(id=id, chap=chap, title=title, model=model, goals=list(goals), theory=list(theory), mistakes=list(mistakes), examples=list(examples), ex=list(ex))
