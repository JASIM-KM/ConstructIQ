from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from MyApp.models import Register, Engineer, EngineerWork, WorkImages,HouseCategory
from MyApp.serializers import RegisterSerializer, EngineerSerializer,EngineerWorkSerializer




@api_view(['GET','POST'])
def register_api(request):

    if request.method == 'GET':
        users = Register.objects.all()
        serializer = RegisterSerializer(users, many=True)

        return Response({
            "status": True,
            "message": "User list fetched successfully",
            "data": serializer.data
        })


    if request.method == 'POST':
        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response({
                "status": True,
                "message": "User registered successfully",
                "data": serializer.data
            }, status=status.HTTP_201_CREATED)

        return Response({
            "status": False,
            "message": "Registration failed",
            "errors": serializer.errors
        }, status=status.HTTP_400_BAD_REQUEST)
    
@api_view(['GET', 'POST'])
def engineer_api(request):

    if request.method == "GET":
        engineers = Engineer.objects.all()
        serializer = EngineerSerializer(engineers, many=True)

        return Response({
            "message": "Engineer list",
            "data": serializer.data
        })


    elif request.method == "POST":
        serializer = EngineerSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response({
                "message": "Engineer registered successfully",
                "data": serializer.data
            })

        return Response({
            "message": "Registration failed",
            "errors": serializer.errors
        }, status=400)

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


@api_view(['GET','POST','PUT','PATCH','DELETE'])
def add_engineer_work(request, id=None):

    # ---------------- GET ----------------
    if request.method == "GET":

        if id:
            work = get_object_or_404(EngineerWork, id=id)
            serializer = EngineerWorkSerializer(work)
            return Response(serializer.data)

        works = EngineerWork.objects.all()
        serializer = EngineerWorkSerializer(works, many=True)

        return Response({
            "message": "Engineer work list",
            "data": serializer.data
        })

    # ---------------- POST ----------------
    if request.method == "POST":

        data = request.data

        engineer = get_object_or_404(Engineer, id=data.get("engineer"))

        # only approved engineers
        if engineer.status != "approved":
            return Response({"error": "Engineer not approved"})

        # ✅ FIX: validate category
        category = get_object_or_404(HouseCategory, id=data.get("category"))

        work = EngineerWork.objects.create(
            engineer=engineer,
            project_name=data.get("project_name"),
            category=category,
            cent=data.get("cent"),
            squarefeet=data.get("squarefeet"),
            expected_amount=data.get("expected_amount"),
            total_amount=data.get("total_amount"),
            time_duration=data.get("time_duration"),
            property_image=request.FILES.get("property_image")
        )

        # ✅ ManyToMany
        features = data.getlist("additional_features")
        if features:
            work.additional_features.set(features)

        # ✅ Multiple images
        images = request.FILES.getlist("images")

        if not images:
            print("❌ No images received")

        for img in images:
            WorkImages.objects.create(work=work, image=img)

        serializer = EngineerWorkSerializer(work)

        return Response({
            "message": "Work added successfully",
            "data": serializer.data
        })

    # ---------------- PUT ----------------
    if request.method == "PUT":

        if not id:
            return Response({"error": "Work ID required"})

        data = request.data
        work = get_object_or_404(EngineerWork, id=id)

        # ✅ validate category
        category = get_object_or_404(HouseCategory, id=data.get("category"))

        work.project_name = data.get("project_name")
        work.category = category
        work.cent = data.get("cent")
        work.squarefeet = data.get("squarefeet")
        work.expected_amount = data.get("expected_amount")
        work.total_amount = data.get("total_amount")
        work.time_duration = data.get("time_duration")

        if request.FILES.get("property_image"):
            work.property_image = request.FILES.get("property_image")

        work.save()

        # update features
        features = data.getlist("additional_features")
        if features:
            work.additional_features.set(features)

        # add new images
        images = request.FILES.getlist("images")
        for img in images:
            WorkImages.objects.create(work=work, image=img)

        serializer = EngineerWorkSerializer(work)

        return Response({
            "message": "Work updated successfully",
            "data": serializer.data
        })

    # ---------------- PATCH ----------------
    if request.method == "PATCH":

        if not id:
            return Response({"error": "Work ID required"})

        work = get_object_or_404(EngineerWork, id=id)

        serializer = EngineerWorkSerializer(
            work,
            data=request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response({
                "message": "Work updated",
                "data": serializer.data
            })

        return Response(serializer.errors)

    # ---------------- DELETE ----------------
    if request.method == "DELETE":

        if not id:
            return Response({"error": "Work ID required"})

        work = get_object_or_404(EngineerWork, id=id)
        work.delete()

        return Response({
            "message": "Work deleted successfully"
        })