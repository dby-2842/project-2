$(function (){
    function bindCaptchaBtnClick(){
        $('#captcha-btn').click(function (event){
            let $this = $(this);
            let email = $("input[name='email']").val();
            if (!email) {
                alert("请输入邮箱！");
                return
            }
            //取消按钮的点击事件
            $this.off('click');

            //发送ajax请求
            $.ajax('/auth/captcha?email='+email,{
                method:'GET',
                success:function (result){
                   if(result['code'] == 200){
                       alert('验证码发送成功！');
                   }else{
                       alert(result['message']);
                   }
                },
                fail:function (error){
                    console.log(error);
                }
            })

            //倒计时
            let countdown=6;
            let timer=setInterval(function (){
                if (countdown <=0 ){
                    $this.text('获取验证码');
                    //清掉定时器
                    clearInterval(timer)
                    //重新绑定点击事件
                    bindCaptchaBtnClick()
                }else {
                    countdown--;
                    $this.text(countdown+'s')
                }
            }, 1000)
        })
    }
    bindCaptchaBtnClick()
})



// $(function() {
//     var $captchaBtn = $('#captcha-btn');
//     var isSending = false;  // 防止重复发送
//
//     $captchaBtn.click(function() {
//         if (isSending) return;
//
//         var email = $('input[name="email"]').val();
//         if (!email) {
//             alert('请先输入邮箱！');
//             return;
//         }
//
//         // 简单验证邮箱格式
//         var emailReg = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
//         if (!emailReg.test(email)) {
//             alert('请输入正确的邮箱格式！');
//             return;
//         }
//
//         // 发送验证码请求
//         isSending = true;
//         $captchaBtn.text('发送中...').prop('disabled', true);
//
//         $.get('/auth/captcha/', {email: email}, function(data) {
//             if (data.code === 200) {
//                 alert('验证码已发送，请查收邮箱！');
//                 // 倒计时60秒
//                 var countdown = 60;
//                 var timer = setInterval(function() {
//                     countdown--;
//                     $captchaBtn.text(countdown + '秒后重新发送');
//                     if (countdown <= 0) {
//                         clearInterval(timer);
//                         $captchaBtn.text('获取验证码').prop('disabled', false);
//                         isSending = false;
//                     }
//                 }, 1000);
//             } else {
//                 alert(data.message);  // 显示错误信息（如“邮箱格式不正确”）
//                 $captchaBtn.text('获取验证码').prop('disabled', false);
//                 isSending = false;
//             }
//         }).fail(function() {
//             alert('发送失败，请稍后重试！');
//             $captchaBtn.text('获取验证码').prop('disabled', false);
//             isSending = false;
//         });
//     });
// });