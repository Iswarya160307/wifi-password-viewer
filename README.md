\# Wi-Fi Password Viewer



A Python tool that retrieves all saved Wi-Fi network names and their passwords on a Windows system using built-in netsh commands.



\# Features

\- Lists all saved Wi-Fi profiles on your system

\- Displays passwords for each saved network

\- Shows total number of saved networks found

\- Clean tabular output format



\# How to Run

python wifi\_password\_viewer.py



\# Example Output

==================================================

&#x20;       WI-FI PASSWORD VIEWER

==================================================



Found 3 saved network(s):



Network Name                   Password

\--------------------------------------------------

MyHomeNetwork                  mypassword123

OfficeWiFi                     No password / Hidden

==================================================



\# Note

\- Run as Administrator for best results

\- Only retrieves passwords for networks saved on your own device

\- Works on Windows only



\# Tech Used

\- Python 3

\- subprocess module

\- Windows netsh command



\# Author

Iswarya

