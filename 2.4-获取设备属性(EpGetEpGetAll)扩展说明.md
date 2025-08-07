← [上一页: 2.3.3 范例](CloudAPI-2.3.3-范例) | [下一页: 2.5 Zigbee设备特定属性说明](2.5-Zigbee设备特定属性说明)

---

## 2.4 获取设备属性(EpGet/EpGetAll)扩展说明

EpGet接口、EpGetAll接口返回的设备与设备列表中，若是ZigBee设备，将会增加："zg_homeid", "zg_nodeid"
标识ZigBee网络PanID以及该节点的ZigBee节点ID。zg_nodeid即时上面文档描述的ZigBee节点的idx，其值为number类型。

#### 例如：

"agt": "AGT_ID",   
"agt_ver": "1.0.72p5",   
"me": "8206",   
"devtype": "ZG04110105000600",   
"name": "Light Dimmer Switch",   
"data": { "L1": { "type": 79, "v": 22, "valts": 1551940803196, "val": 22 }   
"lHeart": 1551940803,   
"stat": 1,   
"zg_homeid": 12596,   
"zg_nodeid": 13619


---

← [上一页: 2.3.3 范例](CloudAPI-2.3.3-范例) | [下一页: 2.5 Zigbee设备特定属性说明](2.5-Zigbee设备特定属性说明)

[📋 返回目录](Home)