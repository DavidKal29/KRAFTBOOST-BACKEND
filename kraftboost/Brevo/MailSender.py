from .brevo import api_instance
import sib_api_v3_sdk
from sib_api_v3_sdk.rest import ApiException
from dotenv import load_dotenv
import os
from kraftboost.settings import SEND_EMAILS

load_dotenv()


class MailSender:

    # Método estático para enviar los mensajes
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

        if SEND_EMAILS:
            try:
                api_instance.send_transac_email(send_smtp_email)
                print("Correo enviado correctamente a {}".format(to_email))
            
            except ApiException as e:
                print("Error al enviar correo:", e)


    # Metodo para enviar email de recuperación
    @classmethod
    def reset_password_message(cls,email,token,FRONTEND_URL):

        subject = 'Recuperación Contraseña'

        #Mensaje de recuperación
        html='''
            <p>🔧 Para recuperar tu contraseña, accede al siguiente enlace👇</p>
            <a href="{}/changePassword/{}">🔁 Reestablecer Contraseña</a>
        '''.format(FRONTEND_URL,token)

        MailSender._send_email(email,subject,html)


    # Metodo para confirmar que la contraseña ha sido cambiada
    @classmethod
    def password_changed(cls,email):

        subject = '🔒Contraseña Actualizada con Éxito✅'

        html = '''
            <h1>¡👋 Saludos!</h1>
            <p>🔐Tu contraseña ha sido cambiada con éxito🎉</p>
            <p>🙏Gracias una vez más por confiar en nosotros💙</p>
        '''

        MailSender._send_email(email,subject,html)



    # Método para confirmar el pedido
    @classmethod
    def confirm_order(cls, user, order, products, FRONTEND_URL):

        #Asunto del correo
        subject = f'🛒 Tu pedido N-{order.number} está en camino!'

        #Dirección completa
        address = f'{user.address}, puerta {user.door}. {user.city.title()} {user.postal_code}, {user.province}'

        #Construimos los productos en una tabla
        products_html = ''
        for p in products:
            
            products_html += f'''
                <tr style="border-bottom:1px solid #ddd;">
                    <td style="padding: 8px 12px;">{p['product'].name}</td>
                    <td style="padding: 8px 12px; text-align: center;">{p['quantity']}</td>
                    <td style="padding: 8px 12px; text-align: right;">{p['product'].price * p['quantity']} €</td>
                </tr>
            '''

        #HTML del correo
        html = f'''
            <div style="color: #333;">
                <h2>¡Gracias por tu pedido! 🥳</h2>
                <p>Estamos preparando tu pedido con mucho cariño. Aquí tienes todos los detalles:</p>

                <p><strong>Número de Pedido:</strong> N-{order.number}</p>
                <p><strong>Envío a:</strong> {address}</p>

                <h3 style="margin-top: 30px;">🧾 Detalles de tu compra:</h3>
                <table style="width: 100%; border-collapse: collapse; background-color: #f9f9f9;">
                    <thead>
                        <tr style="background-color: #eee;">
                            <th style="padding: 10px; text-align: left;">Producto</th>
                            <th style="padding: 10px;">Cantidad</th>
                            <th style="padding: 10px; text-align: right;">Total</th>
                        </tr>
                    </thead>
                    <tbody>
                        {products_html}
                    </tbody>
                </table>

                <p style="margin-top: 20px;"><strong>Total del Pedido:</strong> {order.total_price} €</p>

                <h3 style="margin-top: 30px;">📦 Seguimiento de tu pedido:</h3>
                <p>Puedes revisar el estado de tu pedido en cualquier momento aquí:</p>
                <p><a href="{FRONTEND_URL}/orderDetails/{order.number}">Ver seguimiento del pedido</a></p>

                <p style="margin-top: 30px;">Gracias por confiar en <strong>KraftBoost</strong>❤️</p>
                <p>💪¡Estamos contigo en cada paso hacia tus objetivos!🚀</p>
            </div>
        '''

        MailSender._send_email(user.email,subject,html)

        print('Confirmacion enviada con exito')


    
    