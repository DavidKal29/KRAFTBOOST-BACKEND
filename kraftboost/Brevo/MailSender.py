from .brevo import api_instance
import sib_api_v3_sdk
from sib_api_v3_sdk.rest import ApiException
from dotenv import load_dotenv
import os

load_dotenv()


class MailSender:

    #Método estático para enviar los mensajes
    @staticmethod
    def _send_email(to_email, subject, html):
        sender = {"name": "KraftBoost", "email": os.getenv('EMAIL_SENDER')}
        to = [{"email": to_email}]
        send_smtp_email = sib_api_v3_sdk.SendSmtpEmail(
            to=to,
            html_content=html,
            sender=sender,
            subject=subject
        )

        try:
            api_instance.send_transac_email(send_smtp_email)
            print("Correo enviado correctamente a {}".format(to_email))
        except ApiException as e:
            print("Error al enviar correo:", e)


    #Metodo para enviar email de recuperación
    @classmethod
    def reset_password_message(cls,email,token,FRONTEND_URL):

        subject = 'Recuperación Contraseña'

        #Mensaje de recuperación
        html='''
            <p>🔧 Para recuperar tu contraseña, accede al siguiente enlace👇</p>
            <a href="{}/changePassword/{}">🔁 Reestablecer Contraseña</a>
        '''.format(FRONTEND_URL,token)

        MailSender._send_email(email,subject,html)


    #Metodo para confirmar que la contraseña ha sido cambiada
    @classmethod
    def password_changed(cls,email):

        subject = '🔒Contraseña Actualizada con Éxito✅'

        html = '''
            <h1>¡👋 Saludos!</h1>
            <p>🔐Tu contraseña ha sido cambiada con éxito🎉</p>
            <p>🙏Gracias una vez más por confiar en nosotros💙</p>
        '''

        MailSender._send_email(email,subject,html)

    
    