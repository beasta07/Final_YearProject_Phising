from django.contrib import admin
from .models import *

admin.site.register([evaluationMetrics, StoredModel_scratch,PickleFile,ModelSelected,Account])

