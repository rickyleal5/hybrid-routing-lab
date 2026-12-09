hostname vclient-01
echo 'vclient-01' > /etc/hostname

USERNAME=cisco
PASSWORD='<PASSWORD>'

cat > /etc/network/interfaces <<'EOF'
auto lo
iface lo inet loopback

auto eth0
iface eth0 inet static
    address 192.168.50.10
    netmask 255.255.255.0
    gateway 192.168.50.1
EOF

ip link set eth0 up
ip addr replace 192.168.50.10/24 dev eth0

if ! ip route show default | grep -q 'via 192.168.50.1 dev eth0'; then
    ip route replace default via 192.168.50.1 dev eth0 metric 1 onlink
fi