# NVUE Role

Configures the switches by [rendering](/roles/nvue/templates/features/nvue.j2) a single `startup.yaml` used by [NVUE CLI](https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-515/System-Configuration/NVIDIA-User-Experience-NVUE/NVUE-CLI/), pushing it to the switch `/etc/nvue.d/` folder and applying it. The `startup.yaml` file is the switch startup-configuration. </br>

The following features and services are configured using the NVUE role:
  - [Management network (eth0) IP address and default route](/roles/nvue/templates/features/eth0.j2) 
  - [Switchports](/roles/nvue/templates/features/swp.j2)
  - [Loopback IP address](/roles/nvue/templates/features/loopback.j2)
  - [DNS servers](/roles/nvue/templates/features/services.j2)
  - [NTP servers](/roles/nvue/templates/features/ntp_switch.j2)
  - [Timezone](/roles/nvue/templates/features/nvue.j2)
  - [Syslog server](/roles/nvue/templates/features/syslog.j2)
  - [Hostname](/roles/nvue/templates/features/nvue.j2)
  - [MOTD (pre and post-login)](/roles/nvue/templates/features/message.j2)
  - [Bridge, VLANs and VNI mappings](/roles/nvue/templates/features/vlans.j2)
  - [Peerlink](/roles/nvue/templates/features/peerlink.j2) and [MLAG](/roles/nvue/templates/features/mlag.j2)
  - [SVI, IGMP and VRR](/roles/nvue/templates/features/svi.j2)
  - [BGP unedrlay, PIM-SM, VRFs and EVPN control-plane](/roles/nvue/templates/features/bgp.j2)
  - [NVE interface and parameters](/roles/nvue/templates/features/nve.j2)
  - [SNMP Configuration](/roles/nvue/templates/snmp_server.j2)

## Example 

```bash
cumulus@leaf01:mgmt:~$ nv config show
- header:
    model: vx
    nvue-api-version: nvue_v1
    rev-id: 1.0
    version: Cumulus Linux 5.15.0
- set:
    bridge:
      domain:
        br_default:
          type: vlan-aware
          vlan:
            '10':
              vni:
                '10': {}
            '20':
              vni:
                '20': {}
            '30':
              vni:
                '30': {}
    evpn:
      route-advertise:
        svi-ip: enabled
      state: enabled
    interface:
      bond1:
        bond:
          member:
            swp1: {}
          mlag:
            id: 1
        bridge:
          domain:
            br_default:
              access: 10
      bond1-3:
        bond:
          lacp-bypass: enabled
          mlag:
            state: enabled
          mode: lacp
        bridge:
          domain:
            br_default:
              stp:
                admin-edge: enabled
                auto-edge: enabled
                bpdu-guard: enabled
        link:
          mtu: 9216
        type: bond
      bond2:
        bond:
          member:
            swp2: {}
          mlag:
            id: 2
        bridge:
          domain:
            br_default:
              access: 20
      bond3:
        bond:
          member:
            swp3: {}
          mlag:
            id: 3
        bridge:
          domain:
            br_default:
              access: 30
      eth0:
        ipv4:
          dhcp-client:
            set-hostname: enabled
            state: enabled
        type: eth
        vrf: mgmt
      lo:
        ipv4:
          address:
            10.10.10.1/32: {}
        type: loopback
      peerlink:
        bond:
          member:
            swp49-50: {}
        bridge:
          domain:
            br_default: {}
        type: peerlink
      peerlink.4094:
        base-interface: peerlink
        type: sub
        vlan: 4094
      swp51-54:
        link:
          state:
            up: {}
        type: swp
      vlan10:
        ipv4:
          address:
            10.1.10.2/24: {}
          vrr:
            address:
              10.1.10.1/24: {}
            mac-address: 00:00:5e:00:01:10
        vlan: 10
      vlan10,20:
        vrf: RED
      vlan10,20,30:
        ipv4:
          vrr:
            state: enabled
            vrr-state:
              up: {}
        type: svi
      vlan20:
        ipv4:
          address:
            10.1.20.2/24: {}
          vrr:
            address:
              10.1.20.1/24: {}
            mac-address: 00:00:5e:00:01:20
        vlan: 20
      vlan30:
        ipv4:
          address:
            10.1.30.2/24: {}
          vrr:
            address:
              10.1.30.1/24: {}
            mac-address: 00:00:5e:00:01:30
        vlan: 30
        vrf: BLUE
    mlag:
      backup:
        10.10.10.2: {}
      init-delay: 10
      mac-address: 44:38:39:BE:EF:AA
      peer-ip: linklocal
      priority: 1000
      state: enabled
    nve:
      vxlan:
        arp-nd-suppress: enabled
        mlag:
          shared-address: 10.0.1.12
        source:
          address: 10.10.10.1
        state: enabled
    router:
      bfd:
        profile:
          bgp-underlay-bfd:
            detect-multiplier: 3
            min-rx-interval: 300
            min-tx-interval: 300
        state: enabled
      bgp:
        graceful-restart:
          mode: helper-only
        state: enabled
      vrr:
        state: enabled
    system:
      aaa:
        class:
          nvapply:
            action: allow
            command-path:
              /:
                permission: all
          nvshow:
            action: allow
            command-path:
              /:
                permission: ro
          sudo:
            action: allow
            command-path:
              /:
                permission: all
        role:
          nvue-admin:
            class:
              nvapply: {}
          nvue-monitor:
            class:
              nvshow: {}
          system-admin:
            class:
              nvapply: {}
              sudo: {}
        user:
          cumulus:
            full-name: cumulus
            hashed-password: '*'
            role: system-admin
      api:
        state: enabled
      config:
        auto-save:
          state: enabled
      control-plane:
        acl:
          acl-default-dos:
            inbound: {}
          acl-default-whitelist:
            inbound: {}
      date-time:
        timezone: Etc/UTC
      dns:
        server:
          1.1.1.1:
            vrf: mgmt
          8.8.8.8:
            vrf: mgmt
      docker:
        state: enabled
        vrf: mgmt
      global:
        anycast-mac: 44:38:39:BE:EF:12
      hostname: leaf01
      message:
        post-login: |-
          #####################################################################################
          #                     You are successfully logged in to: leaf01                     #
          #####################################################################################
        pre-login: |-
          #####################################################################################
          #  Welcome to NVIDIA Cumulus VX (TM) 5.15.0                                            #
          #  NVIDIA Cumulus VX (TM) is a community supported virtual appliance designed       #
          #  for experiencing, testing and prototyping NVIDIA Cumulus' latest technology.     #
          #  For any questions or technical support, visit our community site at:             #
          #  https://www.nvidia.com/en-us/support                                             #
          #####################################################################################
      ntp:
        server:
          0.cumulusnetworks.pool.ntp.org:
            iburst: enabled
          1.cumulusnetworks.pool.ntp.org:
            iburst: enabled
          2.cumulusnetworks.pool.ntp.org:
            iburst: enabled
          3.cumulusnetworks.pool.ntp.org:
            iburst: enabled
        vrf: mgmt
      snmp-server:
        listening-address:
          all:
            vrf: mgmt
          all-v6:
            vrf: mgmt
        readonly-community:
          $nvsec$9cb7a999fcb470bcd67cf6b040983cbc:
            access:
              any: {}
        state: enabled
        system-location: evpn_symmetric
      ssh-server:
        state: enabled
      syslog:
        server:
          192.168.200.1:
            vrf: mgmt
      wjh:
        channel:
          forwarding:
            trigger:
              l2: {}
              l3: {}
              tunnel: {}
        state: enabled
    vrf:
      BLUE:
        evpn:
          state: enabled
          vni:
            '4002': {}
        router:
          bgp:
            address-family:
              ipv4-unicast:
                redistribute:
                  connected:
                    state: enabled
                state: enabled
              l2vpn-evpn:
                state: enabled
            autonomous-system: 65101
            router-id: 10.10.10.1
            state: enabled
      RED:
        evpn:
          state: enabled
          vni:
            '4001': {}
        router:
          bgp:
            address-family:
              ipv4-unicast:
                redistribute:
                  connected:
                    state: enabled
                state: enabled
              l2vpn-evpn:
                state: enabled
            autonomous-system: 65101
            router-id: 10.10.10.1
            state: enabled
      default:
        router:
          bgp:
            address-family:
              ipv4-unicast:
                redistribute:
                  connected:
                    state: enabled
                state: enabled
              l2vpn-evpn:
                state: enabled
            autonomous-system: 65101
            neighbor:
              peerlink.4094:
                peer-group: underlay
                type: unnumbered
              swp51:
                peer-group: underlay
                type: unnumbered
              swp52:
                peer-group: underlay
                type: unnumbered
              swp53:
                peer-group: underlay
                type: unnumbered
              swp54:
                peer-group: underlay
                type: unnumbered
            peer-group:
              underlay:
                address-family:
                  l2vpn-evpn:
                    state: enabled
                bfd:
                  profile: bgp-underlay-bfd
                remote-as: external
            router-id: 10.10.10.1
            state: enabled
      mgmt:
        router:
          static:
            0.0.0.0/0:
              address-family: ipv4-unicast
              via:
                192.168.200.1:
                  type: ipv4-address

```

