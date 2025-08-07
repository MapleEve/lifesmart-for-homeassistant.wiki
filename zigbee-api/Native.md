← [上一页: UpgradeModuleFW](ZigBee-UpgradeModuleFW) | [下一页: 2.2 添加ZigBee设备(EpAdd)扩展说明](2.2-添加ZigBee设备(EpAdd)扩展说明)

---

### Native

Native为高级指令，它可以完成如下的功能的执行：

#### 1. 获取智慧中心ZigBee模块固件版本

其参数如下：   
cmd: "ctl"   
proc: "get_network_version"   
查询命令下发指令如下：   
Request参数示例：

```json
{
  "agt": "THE_AGT",
  "act": "Native",
  "actargs": "{\"cmd\": \"ctl\", \"proc\": \"get_network_version\"}"
}
```

若执行成功则Response如下：

```json
{
  "code": 0,
  "message": "LSZG01AGT:0.1.0.7"
}
```

#### 2. 获取ZigBee设备固件版本

其参数如下：   
cmd: "ctl"   
proc: "RequestValue"   
me: "THE_ME"   
zcl: 0x0019,   
endpoint: 1,   
attributeId: 0x0002,   
toServer: 1

查询命令下发指令如下：

Request参数示例：

```json
{
  "agt": "THE_AGT",
  "act": "Native",
  "actargs": "{\"cmd\": \"ctl\", \"proc\": \"RequestValue\", \"me\": \"THE_ME\", \"zcl\": 25, \"endpoint\": 1, \"attributeId\": 2, \"toServer\": 1}"
}
```

若执行成功则Response如下：

```json
{
  "code": 0,
  "message": {
    "state": 0,
    "addr_id": 2,
    "data": [
      0,
      0,
      0,
      36
    ],
    "zcl": 25
  }
}
```

返回的message.data便是需要查询的ZigBee设备的固件版本号。

#### 3. 通知设备OTA升级

其参数如下：   
cmd: "ctl"   
proc: "OtaImageNotify"   
me: "THE_ME" 需要填写实际的ZigBee设备的me属性   
manufacturer_code: 4451,   
image_type: 1,   
newfile_version: 4,

查询命令下发指令如下：

Request参数示例：

```json
{
  "agt": "THE_AGT",
  "act": "Native",
  "actargs": "{\"cmd\": \"ctl\", \"proc\": \"OtaImageNotify\", \"newfile_version\": 4, \"image_type\": 1, \"manufacturer_code\": 4451, \"me\": \"THE_ME\"}"
}
```

若执行成功则Response如下：

```json
{
  "code": 0,
  "message": "success"
}
```

#### 提示：manufacturer_code,image_type,newfile_version参数如何获取？

参考升级的OTA文件，例如OTA文件为"FL01_ZG11630001_00000004"，则其manufacturer_code为0x1163(十进制为4451)
，image_type为0x0001(十进制为1)，newfile_version为0x00000004(十进制为4)。


---

← [上一页: UpgradeModuleFW](ZigBee-UpgradeModuleFW) | [下一页: 2.2 添加ZigBee设备(EpAdd)扩展说明](2.2-添加ZigBee设备(EpAdd)扩展说明)

[📋 返回目录](Home)