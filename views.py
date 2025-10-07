from django.contrib.auth import authenticate
from django.http import JsonResponse

from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import api_view, permission_classes
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Home, Outage, Obstacle, Flood, MarkerVote
from .forms import ProfileForm, UserForm, HomeForm, OutageForm, ObstacleForm, FloodForm
from .utils.process_forms import (
    create_user,
    create_home,
    create_outage,
    create_obstacle,
    create_flood,
)

@api_view(['POST'])
@permission_classes([])
def sign_up(request):
    new_user = request.data
    
    if new_user:       
        user_form = UserForm(new_user)
        profile_form = ProfileForm(new_user)
        
        if user_form.is_valid() and profile_form.is_valid():
            user_info = user_form.cleaned_data
            profile_info = profile_form.cleaned_data
            
            created = create_user(user_info, profile_info)
            if created:
                return JsonResponse({'detail': 'User created successfully'})  
            else:
                return JsonResponse({'error': 'User already exists'})  
        else:
            return JsonResponse({'error': 'Invalid user data'})  

@api_view(['POST'])
@permission_classes([])  
def login(request):
    username = request.data.get('username')
    password = request.data.get('password')
    
    if username and password:
       user = authenticate(username=username, password=password)
    
    if user:
        refresh_token = RefreshToken.for_user(user)
        return JsonResponse({
            'detail': 'Logged in successfully.',
            'refresh': str(refresh_token),
            'access': str(refresh_token.access_token),
        })
    else:
        return JsonResponse({
            'error': 'Invalid credentials.'
            })
        
@api_view(['POST'])
@permission_classes([IsAuthenticated])
def post_outage(request):
    user = request.user
    outage = request.data
        
    if user and outage:        
        home_form = HomeForm(outage)
        outage_form = OutageForm(outage)
        
        if home_form.is_valid() and outage_form.is_valid():
            home_info = home_form.cleaned_data
            outage_info = outage_form.cleaned_data
            
            home_data, created = create_home(home_info, user)
            if created: 
                outage_data = create_outage(outage_info, home_data)
                if outage_data:
                    return JsonResponse({'detail': 'Outage created successfully.'})  
            else:
                return JsonResponse({'error': 'Outage already exists.'}) 

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def post_obstacle(request):
    user = request.user
    obstacle = request.data
        
    if user and obstacle:        
        obstacle_form = ObstacleForm(obstacle_data)
        
        if obstacle_form.is_valid():
            obstacle_info = obstacle_form.cleaned_data
                        
            created = create_obstacle(obstacle_info, user)
            if created:
                return JsonResponse({'detail': 'Obstacle created successfully.'})  
            else:
                return JsonResponse({'error': 'Obstacle already exists'})

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def post_flood(request):
    user = request.user
    flood = request.data
    
    if user and flood:
        flood_form = FloodForm(flood_data)
        
        if flood_form.is_valid():
            flood_info = flood_form.cleaned_data
                        
            created = create_flood(flood_info, user)
            if created:
                return JsonResponse({'detail': 'Flood created successfully.'})  
            else:
                return JsonResponse({'error': 'Flood already exists'})
    
    
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_user_homes(request):
    user = request.user
    homes = Home.objects.filter(user=user)
    
    user_homes = []
    for home in homes:
        user_homes.append({
            'id': home.id,
            'address': home.address,
        })  
    return JsonResponse(user_homes)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_home_outage(request, home_id):
    user = request.user
    try:
        home = Home.objects.get(user=user, id=home_id)
        try:
            outage = Outage.objects.get(home=home)
            return JsonResponse({
                'id': home.id,
                'address': home.address,
                'latitude': outage.latitude,
                'longitude': outage.longitude,
                'status': outage.status,
                'created_at': outage.created_at,
                'updated_at': outage.updated_at,
            })
        except Outage.DoesNotExist:
            return JsonResponse({
                'id': home.id,
                'address': home.address,
                'status': 'No outage reported'
            })
    except Home.DoesNotExist:
        return JsonResponse({'error': 'Home not found'})

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def change_status(request):
    user = request.user
    data = request.data

    home_id = data.get('id')
    home = Home.objects.get(user=user, id=home_id)
    outage = Outage.objects.get(home=home)
    
    new_status = data.get('status')
    if outage.status != new_status:
        outage.status = new_status
        outage.save()
        return JsonResponse({'detail': 'Outage status changed successfully.'})
    else:
        return JsonResponse({'error': 'Outage already exists.'})
        
    
@api_view(['GET'])
@permission_classes([])
def get_outages(request):
    outages = Outage.objects.all()
    outages_data = [
        {
            'id': outage.id,
            'address': outage.home.address,
            'latitude': outage.latitude,
            'longitude': outage.longitude,
            'status': outage.status,
            'created_at': outage.created_at,
            'updated_at': outage.updated_at,
        } for outage in outages
        ]
    return JsonResponse(outages_data)

@api_view(['GET'])
@permission_classes([])
def get_obstacles(request):
    obstacles = Obstacle.objects.all()
    obstacles_data = [
        {
            'id': obstacle.id,
            'latitude': obstacle.latitude,
            'longitude': obstacle.longitude,
            'created_at': obstacle.created_at,
            'updated_at': obstacle.updated_at,
        } for obstacle in obstacles
        ]
    return JsonResponse(obstacles_data)

@api_view(['GET'])
@permission_classes([])
def get_floods(request):
    floods = Flood.objects.all()
    floods_data = [
        {
            'id': flood.id,
            'latitude': flood.latitude,
            'longitude': flood.longitude,
            'created_at': flood.created_at,
            'updated_at': flood.updated_at,
        } for flood in floods
        ]
    return JsonResponse(floods_data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_user_info(request):
    user = request.user
    return JsonResponse({
        'username': user.username,
        'first_name': user.first_name,
        'last_name': user.last_name,
        'email': user.email,
        'phone_number': user.profile.phone_number
    })

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def vote_marker(request):
    user = request.user

    data = request.data
    marker_id = data.get('marker_id')
    marker_type = data.get('marker_type')
    is_upvote = data.get('is_upvote')
    try:
        vote, created = MarkerVote.objects.update_or_create(
            user=user,
            marker_id=marker_id,
            marker_type=marker_type,
            is_upvote=is_upvote
        )
        if created:
            upvotes = MarkerVote.objects.filter(
                marker_type=marker_type,
                marker_id=marker_id,
                is_upvote=True
            ).count()

            downvotes = MarkerVote.objects.filter(
                marker_type=marker_type,
                marker_id=marker_id,
                is_upvote=False
            ).count()
        return JsonResponse({
            'upvotes': upvotes,
            'downvotes': downvotes
        })
    except Exception as e:
        return JsonResponse({'error': str(e)})

@api_view(['GET'])
@permission_classes([])
def get_marker_votes(request):
    user = request.user

    data = request.data
    marker_id = data.get('marker_id')
    marker_type = data.get('marker_type')

    user_vote = MarkerVote.objects.filter(
        user=user,
        marker_id=marker_id,
        marker_type=marker_type,
    ).first()

    upvotes = MarkerVote.objects.filter(
        marker_id=marker_id,
        marker_type=marker_type,
        is_upvote=True
    ).count()

    downvotes = MarkerVote.objects.filter(
        marker_id=marker_id,
        marker_type=marker_type,
        is_upvote=False
    ).count()
    return JsonResponse({
        'user_vote': user_vote.is_upvote if user_vote else None,
        'upvotes': upvotes,
        'downvotes': downvotes
    })

@api_view(['GET'])
@permission_classes([])
def get_statistics(request):
    outages_count = Outage.objects.filter(status='outage').count()
    obstacles_count = Obstacle.objects.count()
    floods_count = Flood.objects.count()
    
    return JsonResponse({
        'outages': outages_count,
        'obstacles': obstacles_count,
        'floods': floods_count
    })

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_marker(request):
    user = request.user
    data = request.data

    marker_id = data.get('marker_id')
    marker_type = data.get('marker_type')
    marker_map = {
        'outage': Outage,
        'obstacle': Obstacle,
        'flood': Flood
     }
    try:
        Marker = marker_map.get(marker_type)
        if Marker == Outage:
            home = Home.objects.get(user=user)
            marker = Outage.objects.get(id=marker_id, home=home)
        else:
            marker = Marker.objects.get(id=marker_id, user=user)
        marker.delete()
        MarkerVote.objects.filter(marker_type=marker_type, marker_id=marker_id).delete()

        return JsonResponse({'detail': f'{marker_type} deleted successfully'})
    except Marker.DoesNotExist:
        return JsonResponse({'error': 'Marker not found'})
    except Exception as e:
        return JsonResponse({'error': str(e)})

@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_home(request, home_id):
    user = request.user

    try:
        home = Home.objects.get(id=home_id, user=user)
        home.delete()
        return JsonResponse({'detail': 'Home deleted successfully'})
    except Home.DoesNotExist:
        return JsonResponse({'error': 'Home not found'})
    except Exception as e:
        return JsonResponse({'error': str(e)})
