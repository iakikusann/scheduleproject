from django.shortcuts import render
from django.views.generic import CreateView,TemplateView
from .forms import CustomUserCreationForm
from django.urls import reverse_lazy

class SignUpView(CreateView):
    '''
    サインアップページのビュー
    '''
    #forms.pyで定義したフォームのクラス
    form_class=CustomUserCreationForm
    #レンダリングするテンプレート
    template_name="signup.html"
    #サインアップ完了後のリダイレクト先のURLパターン
    success_url=reverse_lazy('accounts:signup_success')

    def form_valid(self, form):
        '''
        CreatViewクラスのform_valid()をオーバーライド
        フォームのバリデーションを通過したときに呼ばれる
        フォームのデータ登録を行う

        parameters:
            form(djabgo.forms.Form):
                form_classに格納されているCustomUserCreationFormオブジェクト
            Return:
                HttpResponsRedirectオブジェクト:
                    スーパークラスのform_valid()の戻り値を返すことで、success_urlで認定されているURLにリダイレクトさせる
        '''
        #formオブジェクトのフィールドの値をデータベースに保存
        user=form.save()
        self.object=user
        #戻り値はスーパークラスのform_valid()の戻り値(HttpResponseRedirect)
        return super().form_valid(form)
    
class SignUpSuccessView(TemplateView):
    '''
    サインアップ完了ページのビュー
    '''
    #レンダリングするテンプレート
    template_name="signup_success.html"

class LogoutLoodView(TemplateView):

    #レンダリングするテンプレート
    template_name="logout_lood.html"

