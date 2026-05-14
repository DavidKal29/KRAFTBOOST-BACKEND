from celery import shared_task
from kraftboost.Brevo.MailSender import MailSender
from accounts.models import User
from orders.models import Order
from products.models import Product

@shared_task()
def task_confirm_order(user_id, order_id, cart, FRONTEND_URL):

    user = User.objects.get(id=user_id)
    order = Order.objects.get(id=order_id)
    products = []

    for item in cart:
        product = Product.objects.get(id=item['id'])
        products.append({'product':product, 'quantity':item['quantity']})


    MailSender.confirm_order(user, order, products, FRONTEND_URL)