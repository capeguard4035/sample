from django.views.generic import ListView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from base.models import Order
import json


class OrderIndexView(LoginRequiredMixin, ListView):
  ''' 注文画面用ビュークラス
  '''
  model = Order
  template_name = 'pages/orders.html'
  
  def get_queryset(self):
    '''
    get_queryset の Docstring
    
    :param self: 説明
    '''
    # 注文確定日を降順で
    return Order.objects.filter(user=self.request.user).order_by('-created_at')
  

class OrderDetailView(LoginRequiredMixin, DetailView):
  ''' 注文詳細画面用ビュークラス
  '''
  model = Order
  template_name = 'pages/order.html'

  def get_context_data(self, **kwargs):
    '''
    get_context_data の Docstring
    
    :param self: 説明
    :param kwargs: 説明
    '''
    context = super().get_context_data(**kwargs)
    obj = self.get_object()

    # json -> dict
    context['items'] = json.loads(obj.items)
    context['shipping'] = json.loads(obj.shipping)

    return context
