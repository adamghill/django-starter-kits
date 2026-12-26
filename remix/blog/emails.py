from dj_raincheck import raincheck
from django.core.mail import send_mail


@raincheck
def send_comment_email(title, name, author_email):
    send_mail(f"New comment on {title}", f"From {name}", None, [author_email])
