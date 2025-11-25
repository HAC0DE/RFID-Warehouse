from django.shortcuts import render
from .models import RFIDProduct
from django.http import HttpResponse, JsonResponse



def verifyUser(request):
    product_id = request.GET.get("product_id")   # read ?product_id=
    
    if not product_id:
        return JsonResponse({"status": "ERROR", "message": "product_id is required"})

    try:
        product = RFIDProduct.objects.get(product_id=product_id)

        if product.is_valid_for_scan:
            return JsonResponse({
                "status": "VALID",
                "product": product.product_name,
                "expired": product.is_expired,
                "discontinued": product.discontinued
            })

        else:
            return JsonResponse({
                "status": "INVALID",
                "product": product.product_name,
                "expired": product.is_expired,
                "discontinued": product.discontinued
            })

    except RFIDProduct.DoesNotExist:
        return JsonResponse({"status": "NOT FOUND", "message": "Invalid RFID"})
