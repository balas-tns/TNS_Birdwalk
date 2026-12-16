# Adds what the walk needs to the generated Android manifest: microphone and location permissions,
# notifications (Android 13+), and the foreground service that keeps recording with the screen off.
import re, sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()
perms = ['RECORD_AUDIO', 'MODIFY_AUDIO_SETTINGS', 'ACCESS_FINE_LOCATION', 'ACCESS_COARSE_LOCATION',
         'FOREGROUND_SERVICE', 'FOREGROUND_SERVICE_MICROPHONE', 'FOREGROUND_SERVICE_LOCATION',
         'POST_NOTIFICATIONS', 'WAKE_LOCK']
add = ''.join(f'    <uses-permission android:name="android.permission.{x}" />\n' for x in perms
              if f'android.permission.{x}"' not in s)
s = s.replace('</manifest>', add + '</manifest>')
svc = ('        <receiver android:name="io.capawesome.capacitorjs.plugins.foregroundservice.NotificationActionBroadcastReceiver" />\n'
       '        <service android:name="io.capawesome.capacitorjs.plugins.foregroundservice.AndroidForegroundService"\n'
       '            android:foregroundServiceType="microphone|location" />\n')
if 'AndroidForegroundService' not in s:
    s = s.replace('</application>', svc + '    </application>')
open(p, 'w', encoding='utf-8').write(s)
print('manifest patched')
