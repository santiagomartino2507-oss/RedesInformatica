import subprocess

RED = "192.168.2."

print("=" * 40)
print("      ESCÁNER DE RED")
print("=" * 40)

equipos = []

for i in range(1, 255):

    ip = RED + str(i)

    respuesta = subprocess.run(
        ["ping", "-c", "1", "-W", "1", ip],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )

    if respuesta.returncode == 0:
        print("Equipo encontrado:", ip)
        equipos.append(ip)

print("\nBuscando direcciones MAC...\n")

arp = subprocess.run(
    ["ip", "neigh"],
    capture_output=True,
    text=True
)

for ip in equipos:

    mac = "No encontrada"

    for linea in arp.stdout.splitlines():

        if ip in linea:

            partes = linea.split()

            if "lladdr" in partes:
                mac = partes[partes.index("lladdr") + 1]

            break

    print(f"IP: {ip}   MAC: {mac}")

print("\nEscaneo finalizado.")
print("Equipos encontrados:", len(equipos))