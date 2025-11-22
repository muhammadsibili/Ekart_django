from django.shortcuts import render,redirect
from django.views import View
from django.views.generic import TemplateView
from django.contrib import messages
from app1.models import Product,Cart,Order
from app1.forms import UserRegisterForm,UserLoginForm,CartForm,OrderForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate,login,logout
from django.utils.decorators import method_decorator
from app1.authentication import login_required
from django.core.mail import send_mail,settings

# Create your views here.

class HomeView(View):
    def get(self,request):
        products=Product.objects.all()     #query set[]
        return render(request,"index.html",{"products":products})
    

class ProductView(View):
    def get(self,request,**kwargs):
        products_id=kwargs.get("id")
        product=Product.objects.get(id=products_id)     #query dict{}
        return render(request,"product_detail.html",{'product':product})
    
class UserRegisterView(View):
    def get(self,request):
        register=UserRegisterForm()
        return render(request,"register.html",{'register':register})
    def post(self,request):
        register=UserRegisterForm(request.POST)
        if register.is_valid():
            User.objects.create_user(**register.cleaned_data)
            messages.success(request,"Registration Successfull")
            return redirect('home_view')
        else:
            messages.success(request, "Registration Unsuccessfull")
            return redirect('reg_view')
        
class UserLoginView(View):
    def get(self,request):
        form=UserLoginForm()
        return render(request,"login.html",{"form":form})
    def post(self,request):
        username=request.POST.get("username")
        password=request.POST.get("password")
        responce=authenticate(request,username=username,password=password)
        if responce:
            login(request,responce)
            Product.objects.all()
            return redirect('home_view')
        else:
            return redirect('log_view')
        
@method_decorator(login_required,name="dispatch")
class AddToCartView(View):
    def get(self,request,*args,**kwargs):
        form=CartForm()
        return render(request,"add_to_cart.html",{"form":form})
    
    def post(self,request,*args,**kwargs):
        product=Product.objects.get(id=kwargs.get('id'))
        user=request.user
        quantity=request.POST.get("quantity")
        cart_items=Cart.objects.filter(user=user,product=product).exclude(status="oreder-placed")
        if cart_items:
            cart_items[0].quantity+=int(quantity)
            cart_items[0].save()
            messages.success(request,'Item added to cart')
            return redirect('home_view')
        else:
            Cart.objects.create(user=user,product=product,quantity=quantity)
            messages.success(request,"item added to cart")
            return redirect("home_view")

class LogoutView(View):
    def get(self,request):
        logout(request)
        return redirect("log_view")
    

class CartListView(View):
    def get(self,request):
        cart_list=Cart.objects.filter(user=request.user,status="in-cart")
        return render(request,'cart_list.html',{'cart_list':cart_list})
    

class PlaceOrderView(View):
    def get(self,request,**kwargs):
        cart_instance=Cart.objects.get(id=kwargs.get("id"))
        form=OrderForm()
        return render(request,'add_to_cart.html',{'form':form})
    def post(self,request,**kwargs):
        user=request.user
        email=user.email
        cart_instance=Cart.objects.get(id=kwargs.get("id"))
        address=request.POST.get("address")
        Order.objects.create(address=address,user=user,cart=cart_instance)
        cart_instance.status="order-placed"
        cart_instance.save()
        send_mail("Ekart-order confirmation",
                  f"your order for {cart_instance.product.product_name} is confirmed",settings.EMAIL_HOST,[email])
        messages.success(request,'Order placed successfully')
        return redirect("cart_list")
    
class OrderListView(View):
    def get(self,request):
        orders=Order.objects.filter(user=request.user)
        return render(request,"order_list.html",{'orders':orders})




    



    
        

       
    
