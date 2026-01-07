from django.db import models
from django.utils.crypto import get_random_string
import os


class Tag(models.Model):
  ''' TAGテーブル用モデルクラス
  '''
  slug = models.CharField(max_length=32, primary_key=True)
  name = models.CharField(max_length=32)

  def __str__(self):
    ''' 項目名表示用メソッド
    '''
    return self.name


class Category(models.Model):
  ''' CATEGORYテーブル用モデルクラス
  '''
  slug = models.CharField(max_length=32, primary_key=True)
  name = models.CharField(max_length=32)

  def __str__(self):
    ''' 項目名表示用メソッド
    '''
    return self.name


def create_id():
  ''' 乱数機を使って22桁の文字列を提供する
  '''
  return get_random_string(22)


class Item(models.Model):
  ''' ITEMSテーブル用モデルクラス
  '''

  def upload_image_to(self, filename):
    ''' アップロードした商品画像用URL項目に使用する
    '''
    item_id = self.id
    return os.path.join('static', 'items', item_id, filename)

  # 項目定義
  id = models.CharField(default=create_id, primary_key=True, max_length=22, editable=False)
  name = models.CharField(default='', max_length=50)
  price = models.PositiveIntegerField(default=0)
  stock = models.PositiveIntegerField(default=0)
  description = models.TextField(default='', blank=True)
  sold_count = models.PositiveIntegerField(default=0)
  is_published = models.BooleanField(default=False)
  created_at = models.DateTimeField(auto_now_add=True)
  updated_at = models.DateTimeField(auto_now=True)
  image = models.ImageField(default='', blank=True, upload_to=upload_image_to)
  category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
  tags = models.ManyToManyField(Tag)

  def __str__(self):
    ''' 項目名表示用メソッド
    '''
    return self.name