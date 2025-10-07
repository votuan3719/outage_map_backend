from ..models import Profile, User, Home, Outage, Obstacle, Flood

def create_user(user_info, profile_info):
    user, created = User.objects.get_or_create(
        username=user_info['username'],
        defaults={
            'first_name': user_info['first_name'],
            'last_name': user_info['last_name'],
            'username': user_info['username'],
            'email': user_info['email']},
    )
    profile, created = Profile.objects.get_or_create(
        user=user,
        defaults={
            'user': user,
            'phone_number': profile_info['phone_number']},
    )

    if created:
        user.set_password(user_info['password'])
        user.save()
        profile.save()
    return created        

def create_home(home_info, user):
    home, created = Home.objects.get_or_create(
        address=home_info['address'], 
        zip_code=home_info['zip_code'],
        defaults={
            'user': user,
            'address': home_info['address'], 
            'city': home_info['city'], 
            'state': home_info['state'],
            'zip_code': home_info['zip_code']},
    )

    if created:
        home.save()
    return home, created

def create_outage(outage_info, home):
    outage, created = Outage.objects.get_or_create(
        latitude=outage_info['latitude'], 
        longitude=outage_info['longitude'],
        defaults={
            'home': home,
            'latitude': outage_info['latitude'], 
            'longitude': outage_info['longitude'],
            'status': outage_info['status']},
    )

    if created:
        outage.save()
    return created

def create_obstacle(obstacle_info, user):
    obstacle, created = Obstacle.objects.get_or_create(
        latitude=obstacle_info['latitude'], 
        longitude=obstacle_info['longitude'],
        defaults={
            'user': user, 
            'latitude': obstacle_info['latitude'], 
            'longitude': obstacle_info['longitude']},
    )

    if created:
        obstacle.save()
    return created

def create_flood(flood_info, user):
    flood, created = Flood.objects.get_or_create(
        latitude=flood_info['latitude'], 
        longitude=flood_info['longitude'],
        defaults={
            'user': user,
            'latitude': flood_info['latitude'], 
            'longitude': flood_info['longitude'],}
    )
    
    if created:
        flood.save()
    return created