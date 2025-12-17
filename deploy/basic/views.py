from django.shortcuts import render
from django.http import HttpResponse,JsonResponse
import math
import json
from django.views.decorators.csrf import csrf_exempt
from basic.models import productdetails
# Create your views here.
def home (request):
    return render(request,'home.html')
def sample(request):
    print(request)
    qp1=request.GET.get("name")
    return HttpResponse(f"hello{qp1}")
def sample1(request):
    info={"data":[{"name":"akanksha","location":"hyd"}]}
    return JsonResponse(info)
def sampletag(request):
    return JsonResponse("hello",safe=False)
def pagination(request):
    data=['rose','lilly','lotus','hibiscus','sunflower','tulips','lavender','orchid','jasmine']
    page=int(request.GET.get("page",1))
    limit=int(request.GET.get("limit",3))

    start=(page-1)*limit
    end=page*limit
    total_pages=math.ceil(len(data)/limit)
    result=data[start:end]

    res={"status":"success","current_page":page,"total_pages":total_pages,"data":result}
    return JsonResponse(res)
@csrf_exempt
def createData(request):
    try:
        if request.method=="POST":
            data=json.loads(request.body)
            print(data)
            product=data.get("product")
            price=int(data.get("price"))
            quantity=int(data.get("quantity"))
            total_price=(price*quantity)
        obj =productdetails.objects.create(product=product,price=price,quantity=quantity,total_price=total_price)
        return JsonResponse({"status":"success","data":{
            "product":obj.product,
            "price":obj.price,
            "quantity":obj.quantity,
            "total":obj.total_price
        }})
    except Exception as e:
        return JsonResponse({"statuscode":500,"message":"internal server error"})