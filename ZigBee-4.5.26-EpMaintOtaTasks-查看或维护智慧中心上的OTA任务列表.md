← [上一页: 4.5.25 EpMaintOtaFiles 查看或维护智慧中心上的OTA文件列表](CloudAPI-4.5.25-EpMaintOtaFiles-查看或维护智慧中心上的OTA文件列表) | [下一页: 4.5.27 EpMaintAgtRM 备份或恢复智慧中心上的配置](ZigBee-4.5.27-EpMaintAgtRM-备份或恢复智慧中心上的配置)

---

### 4.5.26 EpMaintOtaTasks 查看或维护智慧中心上的OTA任务列表

#### 4.5.26.1 JSON请求数据格式

| 类型                  | 定义                  | 必须 | 描述                                                                                       |
|:--------------------|:--------------------|:---|:-----------------------------------------------------------------------------------------|
| Interface Name      | EpMaintOtaTasks     |    | 查看或维护智慧中心上当前子设备正在执行OTA升级的任务列表                                                            |
| Partial URL         | api.EpMaintOtaTasks | Y  |                                                                                          |
| Content Type        | application/json    | Y  |                                                                                          |
| HTTP Method         | POST                | Y  |                                                                                          |
| **Request Content** | **system**          |    |                                                                                          |
|                     | &emsp;`ver`         | Y  | 1.0                                                                                      |
|                     | &emsp;`lang`        | Y  | en                                                                                       |
|                     | &emsp;`sign`        | Y  | 签名值                                                                                      |
|                     | &emsp;`userid`      | Y  | User ID                                                                                  |
|                     | &emsp;`appkey`      | Y  | appkey                                                                                   |
|                     | &emsp;`did`         | O  | (可选)终端唯一id。如果在授权时填入了，此处必须填入相同id                                                          |
|                     | &emsp;`time`        | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒                                                             |
|                     | **method**          | Y  | EpMaintOtaTasks                                                                          |
|                     | **params**          |    |                                                                                          |
|                     | &emsp;`agt`         | Y  | 智慧中心ID                                                                                   |
|                     | &emsp;`act`         | Y  | 操作指令，类型为字符串，当前可以为如下：<br/>- Query：查询OTA任务信息<br/>- Remove：删除已经完成的OTA任务<br/>- Add：新建OTA升级任务 |

| | &emsp;`actargs`    | O | 操作指令参数，数据为JSON对象的序列化字符串。操作指令参数与操作指令一一对应，定义如下：<br/>-
Query：actargs可以不用提供;<br/>- Remove：
{key}，key指明需要移除的OTA任务，若key=true则表明删除该智慧中心下所有的已经完成的OTA任务，若key=["key1", "key2"]
则表示批量删除数组指明的已经完成的OTA任务集，若key="key1"
则表示删除特定的已经完成的OTA任务；注意：只能删除已经升级完成的OTA任务。<br/>-
Add：{me，key}，me指明需要升级的子设备，key指明升级的OTA文件。注意：子设备可以调用EpMaintOtaFiles接口的QueryAvailableEps指令查询OTA文件支持的子设备列表。 |
| | **id**             | Y | 消息id号 |

#### 4.5.26.2 范例

- 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；  
agt为AGT_XXXXXXXX，实际需要填写真实数据；

请求地址：svrurl+PartialURL，例如:

`https://api.ilifesmart.com/app/api.EpMaintotaTasks`

##### 请求信息：

```json
{
  "id": 974,
  "method": "EpMaintOtaTasks",
  "system": {
    "ver": "1.0",
    "lang": "en",
    "userid": "1111111",
    "appkey": "APPKEY_xxxxxxxx",
    "time": 1447639497,
    "sign": "SIGN_xxxxxxxx"
  },
  "params": {
    "agt": "AGT_xxxxxxxx",
    "act": "Query"
  }
}
```

##### 签名原始字符串：

```
method:EpMaintOtaTasks, act:Query,agt:AGT_xxxxxxxx,time:1447639497,userid:1111111,usertoken:UsERToKEN_xxxxxxxx,appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_XXXXXXXX
```

##### 回复信息：

```json
{
  "id": 974,
  "code": 0,
  "message": {
    "ZGB752": {
      "id": "ZGB752",
      "cur": 14158,
      "size": 165566,
      "file": "FL01_zG10370104_00000002.ota",
      "tover": "Version 1.0.0.2",
      "sts": 1577443530,
      "ts": 1577444053
    }
  }
}
```

##### 返回数据说明：

id：指示子设备的ld，若为ZigBee设备的ld，其值等于"ZG" + zg_nodeid的十六进制表示，若为CoSS子设备，其值为CoSS设备的me属性，它既是Remove参数的key;

cur：指示当前OTA升级任务的进度，若cur等于size则指明升级已经完成；

size：当前OTA文件的总大小;

file：当前OTA文件的文件名；

tover：当前OTA文件的固件版本号；

sts：当前升级任务的开始时间，为UTC时间，单位为秒；

ts：当前升级任务最近一次反馈的时间，为UTC时间，单位为秒；


---

← [上一页: 4.5.25 EpMaintOtaFiles 查看或维护智慧中心上的OTA文件列表](CloudAPI-4.5.25-EpMaintOtaFiles-查看或维护智慧中心上的OTA文件列表) | [下一页: 4.5.27 EpMaintAgtRM 备份或恢复智慧中心上的配置](ZigBee-4.5.27-EpMaintAgtRM-备份或恢复智慧中心上的配置)

[📋 返回目录](Home)