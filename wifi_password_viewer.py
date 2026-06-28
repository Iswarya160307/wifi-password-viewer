import subprocess

def get_wifi_passwords():
    print("=" * 50)
    print("        WI-FI PASSWORD VIEWER")
    print("=" * 50)

    # Get all saved wifi profiles
    try:
        profiles_output = subprocess.check_output(
            ['netsh', 'wlan', 'show', 'profiles'],
            encoding='utf-8'
        )
    except subprocess.CalledProcessError:
        print("Error: Could not retrieve Wi-Fi profiles.")
        return

    # Extract profile names
    profiles = []
    for line in profiles_output.split('\n'):
        if 'All User Profile' in line:
            profile_name = line.split(':')[1].strip()
            profiles.append(profile_name)

    if not profiles:
        print("No saved Wi-Fi profiles found.")
        return

    print(f"\nFound {len(profiles)} saved network(s):\n")
    print(f"{'Network Name':<30} {'Password'}")
    print("-" * 50)

    for profile in profiles:
        try:
            profile_info = subprocess.check_output(
                ['netsh', 'wlan', 'show', 'profile',
                 profile, 'key=clear'],
                encoding='utf-8'
            )
            password = ""
            for line in profile_info.split('\n'):
                if 'Key Content' in line:
                    password = line.split(':')[1].strip()
            print(f"{profile:<30} {password if password else 'No password / Hidden'}")
        except subprocess.CalledProcessError:
            print(f"{profile:<30} Could not retrieve")

    print("=" * 50)

if __name__ == "__main__":
    get_wifi_passwords()