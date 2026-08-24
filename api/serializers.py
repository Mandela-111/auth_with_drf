
from django.contrib.auth import authenticate
from django.contrib.auth.models import User
from rest_framework import serializers
from rest_framework.serializers import ModelSerializer, Serializer





class RegisterSerializer(ModelSerializer):
    confirm_password = serializers.CharField()

    # pyrefly: ignore [bad-override]
    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'confirm_password']
        extra_kwargs = {
            'password': {'write_only': True},
            # This forces DRF to reject empty string emails automatically
            'email': {'required': True, 'allow_blank': False}
        }





    # using our own custom validation so the error gets noticed with all the serializer
    # drf knows what field to get the value from after we attach it to 'validate_'

    def validate_confirm_password(self, value):
        password = self.initial_data.get('password')

        if password != value:
           raise serializers.ValidationError({"confirm_password": "Passwords must match."})

        return value


    def validate_username(self, value):
        # 1. Remove all spaces
        # 2. Convert to lowercase so logins are case-insensitive
        clean_name = "".join(value.split()).lower()

        if User.objects.filter(username=clean_name).exists():
            raise serializers.ValidationError("Username already taken.")

        return clean_name

    def validate_email(self, value):
        email = value.strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise serializers.ValidationError("Email already in use.")
        return email

    # pyrefly: ignore [unknown-name]
    def create(self, validated_data):
        validated_data.pop('confirm_password', None) # for safety

        return User.objects.create_user(**validated_data)



# this is for displaying the user(s)
class UserListSerializer(ModelSerializer):
    # pyrefly: ignore [bad-override]
    class Meta:
        model = User
        fields = ['id', 'username', 'email']




class LoginSerializer(Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True, allow_blank=False)




    # pyrefly: ignore [bad-override-param-name]
    def validate(self, data):

        # self.initial_data is the raw, unvalidated_data sent by the client before(postman, a curl request, a frontend
        # app.) before DRF touches, cleans or validates it
        # When a client sends a JSON payload to our api, DRF takes that raw data and assigns it to self.initial_data
        # inside the serializer. '.data' keeps only the fields we asked for.
        #
        # For inspecting the exact request the user made, such as counting how many fields that was submitted, or
        # checking for fields that the serializer normally ignores
        if len(self.initial_data) > 2:
            raise serializers.ValidationError("Payload contains too many items. Only username and password fields are allowed.")


        # Todo - Split name if there's a space between them and put them together in lowercase
        username = data.get('username').lower()
        username = "".join(username.split())
        password = data.get('password')



        if username and password:
            user = authenticate(username=username, password=password)


            if not user:
                raise serializers.ValidationError({"Invalid credentials": "username or password is wrong"})

            if not user.is_active:
                raise serializers.ValidationError({"Invalid credentials": "username or password is wrong"})


            data['user'] = user
            return data

        
        return serializers.ValidationError("Must include username and password")
