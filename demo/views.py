def show(request):
    for o in Order.objects.all():
        print(o.customer.name)
