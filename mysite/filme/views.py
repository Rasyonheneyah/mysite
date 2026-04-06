from django.shortcuts import render
from django.http import HttpResponse

def index(request):
    return HttpResponse(""" 
                        <!DOCTYPE html>
<html lang='en'>
<head>
    <meta charset='UTF-8'>
    <meta name='viewport' content='width=device-width, initial-scale=1.0'>
    <title>Document</title>
</head>
<body>
    
</body>
</html>


    """)
