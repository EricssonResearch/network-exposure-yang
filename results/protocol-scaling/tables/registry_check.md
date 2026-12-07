### Registry look-up of catalogue protocols

| protocol | layer | registry | entry found |
|---|---|---|---|
| IPv4 | 2 | ethertype | 0x0800 Xerox |
| IPv6 | 2 | ethertype | 0x86DD USC/ISI |
| LonTalk | 2 | service | lontalk /; lontalk-norm 1628/tcp; lontalk-norm 1628/udp |
| TCP | 3 | protonum | TCP = 6 |
| UDP | 3 | protonum | UDP = 17 |
| QUIC | 3 | service | not found |
| SCTP | 3 | protonum | SCTP = 132 |
| MQTT | 4 | service | mqtt /; mqtt 1883/tcp; mqtt 1883/udp |
| CoAP | 4 | service | coap 5683/tcp; coap 5683/udp |
| AMQP | 4 | service | amqp 5672/sctp; amqp 5672/tcp; amqp 5672/udp |
| RTPS | 4 | service | rtps-dd-mt 7402/tcp; rtps-dd-mt 7402/udp; rtps-dd-ut 7401/tcp |
| HTTP1 | 4 | service | http 80/sctp; http 80/tcp; http 80/udp |
| UACP | 4 | service | opcua-tcp 4840/tcp |
| UADP | 4 | ethertype | 0xB62C OPC Foundation |
| ENIP | 4 | service | EtherNet-IP-1 2222/tcp; EtherNet-IP-1 2222/udp; EtherNet-IP-2 44818/tcp |
| ISOonTCP | 4 | service | iso-tsap 102/tcp; iso-tsap 102/udp |
| KNXnetIP | 4 | service | efcp 3671/tcp; efcp 3671/udp |
| BVLL | 4 | service | bacnet 47808/tcp; bacnet 47808/udp |
| HARTIP | 4 | service | hart-ip 5094/tcp; hart-ip 5094/udp |
| ZIP | 4 | service | z-wave /tcp; z-wave /udp; z-wave 4123/tcp |
| MQTTSN | 4 | service | not found |
| PROFINET | 5 | ethertype | 0x8892 PROFIBUS International |
| EtherCAT | 5 | ethertype | 0x88A4 Beckhoff Automation GmbH & Co KG |
| POWERLINK | 5 | ethertype | 0x88AB B&R Industrial Automation GmbH  |
| SERCOS3 | 5 | ethertype | 0x88CD sercos international e.V. |
| GOOSE | 5 | ethertype | 0x88B8 IEC TC57 |
| ModbusTCP | 5 | service | mbap 502/tcp; mbap 502/udp |
| LwM2M | 5 | service | coap 5683/tcp; coap 5683/udp |
| KNX | 5 | service | knx /tcp; knx /udp |
| DLMS | 5 | service | dlms-cosem 4059/tcp; dlms-cosem 4059/udp |
| DNP3 | 5 | service | dnp 20000/sctp; dnp 20000/tcp; dnp 20000/udp |
| IEC104 | 5 | service | iec-104 2404/tcp; iec-104 2404/udp |
| MMS | 5 | service | iso-tsap 102/tcp; iso-tsap 102/udp |
| S7comm | 5 | service | iso-tsap 102/tcp; iso-tsap 102/udp |
| OCPP | 5 | service | not found |
| VXLAN | T | service | vxlan 4789/udp |
| L2TPv3 | T | protonum | L2TP = 115 |
| GRE | T | protonum | GRE = 47 |
| ESP | T | protonum | ESP = 50 |
| IPIP | T | protonum | IPv4 = 4; IPv6 = 41 |
| WireGuard | T | service | not found |
| OpenVPN | T | service | openvpn 1194/tcp; openvpn 1194/udp |

38 look-ups with a registry entry; catalogue entries without a look-up are link technologies, fieldbuses and application profiles that these three registries do not list.
