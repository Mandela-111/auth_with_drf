from rest_framework.authentication import TokenAuthentication
from rest_framework.decorators import api_view, authentication_classes, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import RegisterSerializer, LoginSerializer, UserListSerializer
from rest_framework import status
from django.contrib.auth.models import User

from django.db import IntegrityError
from rest_framework.authtoken.models import Token


# the comments are mine not AI's I know you're looking at this and going 'look at all this slop' because of the unholy
# number of comments in here(writing concepts down make me understand them better)

# apparently there's pre-validation and DB-level fallback that I didn't know of


class RegisterAPI(APIView):


    def post(self, request):
        data = request.data


        # TODO - make names coming in all lowercase so even if a right
        #   login request is in a different case it can go through
        serializer = RegisterSerializer(data=data)


        if serializer.is_valid():

            # to take care of race conditions
            try:
                # this is a valid user object
                user = serializer.save()


                # _ = the boolean created (True if newly created, False if it already existed) _ is a Python convention
                # for “I’m intentionally ignoring this value.”
                token, _ = Token.objects.get_or_create(user=user)


                # integrity error handles DB race conditions
            except IntegrityError:
                return Response(
                    {"success": False, "errors": {"username": ["Username already taken."]}},
                    status=400,
                )

            return Response(
                {"success": True,

                 "user": UserListSerializer(user).data,
                 "token": token.key
                 },
                status=201,
            )

        return Response(
            {
                "message": False,
                "error": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    def get(self, request):
        users = User.objects.all()
        serializer = UserListSerializer(users, many=True)

        return Response(
            {
                "users": serializer.data
            }
        )



class LoginAPI(APIView):

    def post(self, request):
        data = request.data


        serializer = LoginSerializer(data=data)

        if serializer.is_valid():
            user = serializer.validated_data['user']
            token, _ = Token.objects.get_or_create(user=user)

            return Response({
                "message": True,
                "user": UserListSerializer(user).data,
                "token": token.key
            }, status=status.HTTP_200_OK)


        return Response(
            {
                "message": False,
                "error": serializer.errors
            },
            status=status.HTTP_400_BAD_REQUEST
        )

@api_view(['GET'])
@authentication_classes([TokenAuthentication])
@permission_classes([IsAuthenticated])
def test_token(request):
    return Response("passed for {}".format(request.user.email))