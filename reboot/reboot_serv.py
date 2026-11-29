import time
import subprocess
nam_serv = []
def reboot():
    try:
        print(">>Load service-name.config")
        f = open("/home/pi/tgn_smart_home/reboot/service-name.config","r")
    except IOError:
        print("cannot open ip_socket_list.config.... file not found")
    else:
        global nam_serv
        for line in f:
            nam_serv.append(line.rstrip())
    print("#-----------------------------------------------------------------------")
    num = len(nam_serv)
    x = num-1
    for i in range(num):
        print("Stop " + nam_serv[x])
        cmd = "systemctl stop "+nam_serv[x]
        subprocess.call(cmd,shell=True)
        x = x - 1
        ++i
        time.sleep(0.5)
    print("#-----------------------------------------------------------------------")
    print("Wait 10 Sec.")
    time.sleep(10)
    print("#-----------------------------------------------------------------------")
    for i in range(num):
        print("Start " + nam_serv[i])
        cmd = "systemctl start "+nam_serv[i]
        subprocess.call(cmd,shell=True)
        ++i
        time.sleep(2)
    print("#-----------------------------------------------------------------------")
reboot()