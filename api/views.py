from django.http import JsonResponse
from django.utils import timezone
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.exceptions import NotFound

from .models import Item
from .serializers import ItemSerializer


@api_view(['GET'])
def root(request):
    return Response({
        "ok": True,
        "service": "django-python-monolithic-boilerplate",
        "version": "0.1.0",
        "endpoints": [
            "GET /health",
            "GET /api/v1/items",
            "POST /api/v1/items",
            "GET /api/v1/items/<id>",
            "PATCH /api/v1/items/<id>",
            "DELETE /api/v1/items/<id>",
        ]
    })


@api_view(['GET'])
def health(request):
    return Response({
        "ok": True,
        "status": "healthy",
        "timestamp": timezone.now().isoformat(),
    })


@api_view(['GET', 'POST'])
def item_list(request):
    if request.method == 'GET':
        items = Item.objects.all()
        serializer = ItemSerializer(items, many=True)
        return Response({"ok": True, "data": {"items": serializer.data}})

    serializer = ItemSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"ok": True, "data": {"item": serializer.data}}, status=status.HTTP_201_CREATED)
    return Response({"ok": False, "error": {"code": "VALIDATION_ERROR", "message": serializer.errors}}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET', 'PATCH', 'DELETE'])
def item_detail(request, pk):
    try:
        item = Item.objects.get(pk=pk)
    except Item.DoesNotExist:
        return Response({
            "ok": False,
            "error": {"code": "NOT_FOUND", "message": "Item not found"}
        }, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = ItemSerializer(item)
        return Response({"ok": True, "data": {"item": serializer.data}})

    if request.method == 'PATCH':
        serializer = ItemSerializer(item, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response({"ok": True, "data": {"item": serializer.data}})
        return Response({"ok": False, "error": {"code": "VALIDATION_ERROR", "message": serializer.errors}}, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'DELETE':
        item.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
