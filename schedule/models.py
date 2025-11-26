
from django.db import models
from accounts.models import CustomUser

class Event(models.Model):
    '''
    投稿されたデータを管理するモデル
    CustomUserモデル(のuser_id)とPhotoPostモデルを1対多の関係で結びつける
    CustomUserが親でPhotoPostが子の関係となる
    '''
    user=models.ForeignKey(
        CustomUser,
        #フィールドのタイトル
        verbose_name='ユーザー',
        #
        on_delete=models.CASCADE
        )
    '''
    Categotyモデル(のtitle)とPhotoPostモデルを1対多の関係で結びつける
    Categoryが親でPhotoPostが子の関係となる
    '''
    #タイトル用のフィールド
    title=models.CharField(
        verbose_name='タイトル',    
        max_length=200              
        )
    #コメント用のフィールド
    comment=models.TextField(
        verbose_name='コメント',    
        blank=True
        )

    #投稿日時のフィールド
    start=models.DateTimeField(verbose_name='開始日時',)
    end=models.DateTimeField(verbose_name='終了日時',)
    
    def __str__(self):
        return self.title
    