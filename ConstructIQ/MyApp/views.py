from rest_framework.decorators import api_view
from rest_framework.response import Response
from MyApp.models import Register, Engineer, EngineerWork, WorkImages
from MyApp.serializers import RegisterSerializer, EngineerSerializer,EngineerWorkSerializer





@api_view(['GET','POST'])
def register_api(request):

    if request.method == 'GET':
        users = Register.objects.all()
        serializer = RegisterSerializer(users, many=True)

        return Response({
            "message": "User list fetched successfully",
            "data": serializer.data
        })


    if request.method == 'POST':
        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():
            user = serializer.save()

            return Response({
                "message": "User registered successfully",
                "data": {
                    "id": user.id,
                    "name": user.name,
                    "email": user.email,
                    "password": user.password,
                    "phone": user.phone,
                    "address": user.address,
                    "user_type": user.user_type
                }
            })

        return Response({
            "message": "Registration failed",
            "errors": serializer.errors
        })

@api_view(['GET','POST'])
def engineer_api(request):
    if request.method == 'GET':
        data = Engineer.objects.all()
        serializer = EngineerSerializer(data, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = EngineerSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        

@api_view(['POST'])
def login_api(request):
    email = request.data.get('email')
    password = request.data.get('password')

    # ---- ENGINEER LOGIN ----
    engineer = Engineer.objects.filter(
        email=email,
        password=password,
        user_type='engineer'
    ).first()

    if engineer:
        if engineer.status != "approved":
            return Response({
                "status": False,
                "message": "Engineer not approved yet"
            })

        return Response({
            "status": True,
            "role": "engineer",
            "message": "Engineer login successful",
            "id": engineer.id,
            "name": engineer.name,
            "email": engineer.email
        })


    # ---- CUSTOMER LOGIN ----
    user = Register.objects.filter(
        email=email,
        password=password,
        user_type='customer'
    ).first()

    if user:
        return Response({
            "status": True,
            "role": "customer",
            "message": "User login successful",
            "id": user.id,
            "name": user.name,
            "email": user.email
        })

    return Response({
        "status": False,
        "message": "Invalid email or password"
    })


@api_view(['POST'])
def add_engineer_work(request):

    data = request.data

    work = EngineerWork.objects.create(
        engineer_id=data.get("engineer"),
        project_name=data.get("project_name"),
        category=data.get("category"),
        cent=data.get("cent"),
        squarefeet=data.get("squarefeet"),
        expected_amount=data.get("expected_amount"),
        total_amount=data.get("total_amount"),
        additional_features=data.get("additional_features"),
        time_duration=data.get("time_duration"),
        property_image=request.FILES.get("property_image")
    )

    images = request.FILES.getlist("images")

    for img in images:
        WorkImages.objects.create(work=work, image=img)

    serializer = EngineerWorkSerializer(work)

    return Response(serializer.data)
