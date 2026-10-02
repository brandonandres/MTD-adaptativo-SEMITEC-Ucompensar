from mininet.net import Mininet;
from mininet.node import OVSSwitch;
from mininet.cli import CLI

def crear_red():
	net = Mininet(controller=None, switch=OVSSwitch)
	s2 = net.addSwitch('S2_Admin')
	pc_a1 = net.addHost('PC_A1', ip='10.0.10.11/24')
	pc_a2 = net.addHost('PC_A2', ip='10.0.10.12/24')
	srv_admin = net.addHost('Srv_Admin', ip='10.0.10.100/24')
	s4 = net.addSwitch('S4_Lab')
	pc_l1 = net.addHost('PC_L1', ip='10.0.30.11/24')
	pc_l2 = net.addHost('PC_L2', ip='10.0.30.12/24')
	srv_lab = net.addHost('Srv_Lab', ip='10.0.30.100/24')
	net.addLink(s2, pc_a1)
	net.addLink(s2, pc_a2)
	net.addLink(s4, pc_l1)
	net.addLink(s4, pc_l2)
	net.addLink(s2, s4)
	net.addLink(s2, srv_admin)
	net.addLink(s4, srv_lab)
	net.start()
	CLI(net)
crear_red()
