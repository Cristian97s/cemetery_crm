from django.db import transaction
from rest_framework import viewsets, permissions, status
from rest_framework.response import Response
from .models import Client, Plot, Contract, Payment
from .serializers import ClientSerializer, PlotSerializer, ContractSerializer, PaymentSerializer

class ClientViewSet(viewsets.ModelViewSet):
    queryset = Client.objects.all()
    permission_classes = [permissions.AllowAny]
    serializer_class = ClientSerializer

class PlotViewSet(viewsets.ModelViewSet):
    queryset = Plot.objects.all()
    permission_classes = [permissions.AllowAny]
    serializer_class = PlotSerializer

class ContractViewSet(viewsets.ModelViewSet):
    queryset = Contract.objects.all().select_related('client','plot','seller')
    serializer_class = ContractSerializer

    def create(self, request, *args, **kwargs):
        with transaction.atomic():
            serializer = self.get_serializer(data=request.data)
            serializer.is_valid(raise_exception=True)
            plot = serializer.validated_data['plot']
            if plot.status != 'available':
                return Response({'detail': 'Plot not available'}, status=status.HTTP_400_BAD_REQUEST)
            contract = serializer.save()
            plot.status = 'sold'
            plot.save()
            return Response(self.get_serializer(contract).data, status=status.HTTP_201_CREATED)


class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all()
    permission_classes = [permissions.AllowAny]
    serializer_class = PaymentSerializer
