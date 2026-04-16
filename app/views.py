from django.shortcuts import render
from django.http import HttpResponse
from rest_framework import status, viewsets
from .models import Student
from .serilaizer import Stu_Serializer
from rest_framework.permissions import IsAuthenticated

# Create your views here.
class StudentViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]
    queryset = Student.objects.all()
    serializer_class = Stu_Serializer



import openpyxl
def home(req):
    return render(req,'home.html')

def download_excel(req):
    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Data" # Data is tab name in excel sheet.
    
    # Header row
    ws.append(["ID", "Name", "Age","Email","City"])
    for i in Student.objects.all():
            ws.append([i.id, i.Name, i.Age,i.Email, i.City])

    # Prepare response
    response = HttpResponse(content_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
    response["Content-Disposition"] = "attachment; filename=student.xlsx" # student is excel file predefine name
    wb.save(response)
    return response


import csv
def download_csv(request):

    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="data.csv"'
    writer = csv.writer(response)
    
    # Header row
    writer.writerow(["ID", "Name", "Age","Email", "City"])
    
    # Data rows
    for obj in Student.objects.all():
        writer.writerow([obj.id, obj.Name,obj.Age,obj.Email, obj.City])
    return response


from django.template.loader import get_template
from xhtml2pdf import pisa

def download_pdf(request):
    template_path = 'pdftemplete.html'
    data = {'records': Student.objects.all().values()}
    
    # Load and render the HTML template
    template = get_template(template_path)
    html = template.render(data)
    
    # Create a response object and specify content_type as PDF
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="data.pdf"'
    
    # Create PDF
    pisa_status = pisa.CreatePDF(html, dest=response)
    
    if pisa_status.err:
        return HttpResponse('We had some errors <pre>' + html + '</pre>')
    return response