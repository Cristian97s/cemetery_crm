from rest_framework import serializers
from .models import Client, Plot, Contract, Payment

class ClientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Client
        fields = '__all__' # se puede usar las duplas comillas para traer todos los campos del modelo
        read_only_fields = ('created_at',)

class PlotSerializer(serializers.ModelSerializer):
    class Meta:
        model = Plot
        fields = '__all__'
        read_only_fields = ('created_at',)

class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = '__all__'
        read_only_fields = ('paid_at', 'created_by',)

class ContractSerializer(serializers.ModelSerializer):
    payments = PaymentSerializer(many=True, read_only=True)
    client_name = serializers.CharField(source='client.full_name', read_only=True)
    plot_code = serializers.CharField(source='plot.code', read_only=True)
    
    class Meta:
        model = Contract
        fields = '__all__'
        read_only_fields = ('created_at',)

