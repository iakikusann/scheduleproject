
from django.views.generic import TemplateView,ListView
#django.views.genericからCreateViewをインポート
from django.views.generic import CreateView
#django.urlsからreverse_lazyをインポート
from django.urls import reverse_lazy
#FormsモジュールからPhotoPostFormをインポート
from .forms import EventForm
#modelsモジュールからモデルPhotPostをインポート
from .models import Event
#methed_decoratorをインポート
from django.utils.decorators import method_decorator
#login_requiredをインポート
from django.contrib.auth.decorators import login_required
from django.views.generic import DetailView
from django.views.generic import DeleteView
from django.views.generic import UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin

from django.views.generic import FormView
from .forms import QuestionForm
from django.contrib import messages
from django.core.mail import EmailMessage

class IndexView(ListView):
    '''トップページのビュー
    '''
    #index.htmlをレンダリングする
    template_name='index.html'

    #モデルBlogPostのオブジェクトにorder_by()を適用して投稿日時を降順で並べ替える
    queryset=Event.objects.order_by('-start')
    #1ページに表示するレコードの件数
    paginate_by=4


@method_decorator(login_required,name='dispatch')
class CreateEventView(CreateView):
    form_class=EventForm
    model=Event
    template_name="event_add.html"
    success_url=reverse_lazy('schedule:add_done')

    def form_valid(self, form):
        adddata=form.save(commit=False)
        adddata.user=self.request.user
        adddata.save()
        return super().form_valid(form)
    
class AddSuccessView(TemplateView):
    '''
    投稿完了ページのビュー
    '''
    #index.htmlをレンダリングする
    template_name='add_success.html'

class EventDetailView(DetailView):
    '''
    詳細ページのビュー
    投稿記事の詳細を表示するのでDetalViewを継承する
    Attributes：
        template_name:レンダリングするテンプレート
        model:モデルのクラス
    '''
    #post.htmlをレンダリングする
    template_name='schedule_detail.html'
    #クラス変数modelにモデルBlogPostを設定
    model=Event


class MypageView(ListView):
    '''
    マイページのビュー
    Attributes:
        template_name:レンダリングするテンプレート
        paginate_by:１ページに表示するレコードの件数
    '''
    #mypage.htmlをレンダリングする
    template_name='mypage.html'
    #１ページに表示するレコードの件数
    paginate_by=4

    def get_queryset(self):
        '''
        クエリを実行する
        self.kwargsの取得が必要なため、クラス変数querysetではなく、get_queryset()のオーバーライドによりクエリを実行する
        Returns:
            クエリによって取得されたリコード
        '''
        #現在ログインしているユーザー名はHttpRequest.userに格納されている
        #filter(userフィールド=userオブジェクト)で絞り込む
        queryset=Event.objects.filter(user=self.request.user).order_by('-start')
        return queryset
    
class ScheduleDeleteView(DeleteView):
    '''
    レコード削除を行うビュー

    Attributes:
        model:モデル
        template_name:レンダリングするテンプレート
        paginate_by:１ページに表示するレコードの件数
        success_url:削除完了後のリダイレクト先のＵＲＬ
    '''
    #捜査の対象はPhotoPostモデル
    model=Event
    #photo_delete.htmlをレンダリングする
    template_name='schedule_delete.html'
    #処理完了後にマイページをリダイレクト
    success_url=reverse_lazy('schedule:mypage')

    def delete(self, request, *args, **kwargs):
        '''
        レコード削除を行う

        Paremeters:
            self:PhotoDeleteViewオブジェクト
            request:WSGIRequest(HttpRequest)オブジェクト
            args:引数として渡される辞書(dict)
            kwargs:キーワード付きの辞書(dict)
                {'pk':21}のようにレコードのidが渡される

            Returns:
                HttpResponseRedirect(success_url)を返してsuccess_urlにリダイレクト
        '''
        #スーパークラスのdelete()を実行
        return super().delete(request,*args, **kwargs)
    
@method_decorator(login_required, name='dispatch')
class EventUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Event
    form_class = EventForm
    template_name = 'event_edit.html' 
    success_url = reverse_lazy('schedule:mypage')
        
    def test_func(self):
        event = self.get_object()
        return event.user == self.request.user
    
class QuestionView(FormView):
    template_name='question.html'
    form_class= QuestionForm
    success_url=reverse_lazy('schedule:question')

    def form_valid(self, form):
        name = form.cleaned_data['name']
        email = form.cleaned_data['email']
        title = form.cleaned_data['question_title']
        message = form.cleaned_data['question_detail']
        
        subject = 'お問い合わせ：{}'.format(title)
        message = '送信者名：{0}\nメールアドレス：{1}\nタイトル：{2}\nメッセージ：{3}'.format(name, email, title, message)
        
        from_email = 'kmm2559349@stu.o-hara.ac.jp'
        to_list = ['kmm2559349@stu.o-hara.ac.jp']
        
        message = EmailMessage(subject=subject, body=message,from_email=from_email, to=to_list)
        message.send()
        
        messages.success(self.request, 'お問い合わせは正常に送信されました')
        return super().form_valid(form)

        
