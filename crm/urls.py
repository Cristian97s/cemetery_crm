from rest_framework.routers import DefaultRouter
from .api import ClientViewSet, PlotViewSet, ContractViewSet, PaymentViewSet

router = DefaultRouter()

router.register(r'api/clients', ClientViewSet, basename='clientes')
router.register(r'api/plots', PlotViewSet, basename='terrenos')
router.register(r'api/contracts', ContractViewSet, basename='contratos')
router.register(r'api/payments', PaymentViewSet, basename='pagos')

urlpatterns = router.urls