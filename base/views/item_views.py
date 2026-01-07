from django.shortcuts import render
from django.views.generic import ListView, DetailView
from base.models import Item, Category, Tag


class IndexListView(ListView):
  ''' トップページ画面
  '''
  model = Item
  template_name = 'pages/index.html'
  queryset = Item.objects.filter(is_published=True)   # 追記


class ItemDetailView(DetailView):
  ''' 詳細画面
  '''
  model = Item
  template_name = 'pages/item.html'


class CategoryListView(ListView):
  '''
  CategoryListView の Docstring
  '''
  model = Item
  template_name = 'pages/list.html'
  paginate_by = 2

  def get_queryset(self):
    '''
    get_queryset の Docstring
    
    :param self: 説明
    '''
    self.category = Category.objects.get(slug=self.kwargs['pk'])
    
    return Item.objects.filter(is_published=True, category=self.category)
  
  def get_context_data(self, **kwargs):
    '''
    get_context_data の Docstring
    
    :param self: 説明
    :param kwargs: 説明
    '''
    context = super().get_context_data(**kwargs)
    context['title'] = f'Category #{self.category.name}'
    
    return context


class TagListView(ListView):
  '''
  TagListView の Docstring
  '''
  model = Item
  template_name = 'pages/list.html'
  paginate_by = 2

  def get_queryset(self):
    '''
    get_queryset の Docstring
    
    :param self: 説明
    '''
    self.tag = Tag.objects.get(slug=self.kwargs['pk'])

    return Item.objects.filter(is_published=True, tags=self.tag)
  
  def get_context_data(self, **kwargs):
    '''
    get_context_data の Docstring
    
    :param self: 説明
    :param kwargs: 説明
    '''
    context = super().get_context_data(**kwargs)
    context['title'] = f'Tag #{self.tag.name}'

    return context
