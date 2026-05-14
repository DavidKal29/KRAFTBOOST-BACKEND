from celery import shared_task
from kraftboost.Brevo.MailSender import MailSender


@shared_task
def task_reset_password(email,token,FRONTEND_URL):
    MailSender.reset_password_message(email,token,FRONTEND_URL)


@shared_task
def task_password_changed(email):
    MailSender.password_changed(email)

    