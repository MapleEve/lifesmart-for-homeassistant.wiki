← [上一页: 4.5.24 EpAddIDev 把搜索到的附近IP网络设备添加到智慧中心](CloudAPI-4.5.24-EpAddIDev-把搜索到的附近IP网络设备添加到智慧中心) | [下一页: 4.5.26 EpMaintOtaTasks 查看或维护智慧中心上的OTA任务列表](ZigBee-4.5.26-EpMaintOtaTasks-查看或维护智慧中心上的OTA任务列表)

---

### 4.5.25 EpMaintOtaFiles 查看或维护智慧中心上的OTA文件列表

#### 4.5.25.1 JSON请求数据格式

| 类型                  | 定义                  | 必须 | 描述                                                                                                                                                                                   |
|:--------------------|:--------------------|:---|:-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Interface Name      | EpMaintOtaFiles     |    | 查看或维护智慧中心上可供子设备升级固件版本使用的OTA文件列表                                                                                                                                                      |
| Partial URL         | api.EpMaintOtaFiles | Y  |                                                                                                                                                                                      |
| Content Type        | application/json    | Y  |                                                                                                                                                                                      |
| HTTP Method         | POST                | Y  |                                                                                                                                                                                      |
| **Request Content** | **system**          |    |                                                                                                                                                                                      |
|                     | &emsp;`ver`         | Y  | 1.0                                                                                                                                                                                  |
|                     | &emsp;`lang`        | Y  | en                                                                                                                                                                                   |
|                     | &emsp;`sign`        | Y  | 签名值                                                                                                                                                                                  |
|                     | &emsp;`userid`      | Y  | User ID                                                                                                                                                                              |
|                     | &emsp;`appkey`      | Y  | appkey                                                                                                                                                                               |
|                     | &emsp;`did`         | O  | (可选)终端唯一id。如果在授权时填入了，此处必须填入相同id                                                                                                                                                      |
|                     | &emsp;`time`        | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒                                                                                                                                                         |
|                     | **method**          | Y  | EpMaintOtaFiles                                                                                                                                                                      |
|                     | **params**          |    |                                                                                                                                                                                      |
|                     | &emsp;`agt`         | Y  | 智慧中心ID                                                                                                                                                                               |
|                     | &emsp;`act`         | Y  | 操作指令，类型为字符串，当前可以为如下：<br/>- AddByUrl：告知URL地址，下载OTA文件到智慧中心；<br/>- AddByBin：直接提供OTA文件的原始数据给智慧中心；<br/>- Query：查询OTA文件信息<br/>- Remove：删除OTA文件<br/>- QueryAvailableEps：查询可以使用该OTA文件升级的设备列表 |

| | &emsp;`actargs`    | O | 操作指令参数，数据为JSON对象的序列化字符串。操作指令参数与操作指令一一对应，定义如下：<br/>-
AddByUrl：{key，url}，url参数指明可被下载的OTA文件的地址，url必须为HTTP或HTTPS协议；key为可选参数，若不提供key则key为url提供的下载地址中的文件名称，请谨慎使用key参数，key参数的命名必须正确，否则升级将可能失败，若无必要，无需设置key参数，使用缺省名称即可。<br/>-
AddByBin: {key,
cont}，key指明该OTA文件的标识，不同于AddByUrl，这里key必须提供，不能为空，cont指明OTA文件内容，为便在JSON中传输，Cont为原始OTA文件的标准Base64编码；<br/>-
Query：actargs可以不用提供;<br/>-
Remove：{keys}，keys指明需要移除的OTA文件，若keys=true则表明删除该智慧中心下所有的OTA文件，若keys=["key1", "key2"]
则表示批量删除数组指明的OTA文件集，若keys="key1"则表示删除特定的OTA文件;<br/>- QueryAvailableEps: {keys},
keys指明需要查询的OTA文件列表，其值为字符串数组，指明需要查询的OTA文件列表，若不指明keys则表示查询智慧中心下所有的OTA文件。 |
| | **id**             | Y | 消息id号 |

#### 4.5.25.2 范例

- 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；  
agt为AGT_XXXXXXXX，实际需要填写真实数据；

请求地址：svrurl+PartialURL，例如：

`https://api.ilifesmart.com/app/api.EpMaintOtaFiles`

##### 请求信息：

```json
{
  "id": 974,
  "method": "EpMaintOtaFiles",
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
    "act": "AddByUrl",
    "actargs": "{\"url\": \"http://www.ilifesmart.com/upgrade/test/FL01_03040d10_00000631.ota\"}"
  }
}
```

##### 签名原始字符串：

```
method:EpMaintOtaFiles,act:AddByUrl, actargs:{"url": "http://www.ilifesmart.com/upgrade/test/FL01_03040d10_00000631.ota"},agt:AGT_xxxxxxxx,time:1447639497,userid:1111111,usertoken:UsERToKEN_xxxxxxxx, appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_XXXXXXXX
```

##### 回复信息：

```json
{
  "id": 974,
  "code": 0,
  "message": "success"
}
```

**提示：**

若是查询命令，则返回的OTA文件列表如下所示：

```json
{
  "code": 0,
  "message": {
    "MAXFILELEN": 1048576,
    "MAXSTORESIZE": 5242880,
    "files": [
      {
        "key": "FL01_zG10370104_00000002.ota",
        "size": 165868
      }
    ]
  }
}
```

说明：

- MAXFILELEN：指明单个OTA文件允许的最大大小，单位byte
- MAXSTORESIZE：指明整个磁盘空间的最大容量，单位byte
- key：标识该OTA文件
- size：指明该OTA文件的大小

**提示：**

若是QueryAvailableEps命令，则返回的OTA文件列表如下所示：

```json
{
  "code": 0,
  "message": {
    "FL0103580000_00000605.ota": [
      {
        "me": "a0db",
        "ver": "0.1.6.5",
        "devtype": "SL_LI_WW",
        "fullCls": "SL_LI_WW V3",
        "name": "Dimming LEDDriver",
        "otaVer": "6.5",
        "epVer": "6.4",
        "supportOta": true,
        "needOta": true,
        "lsid": "AlgAACfu0f7_hDwAw",
        "rfic": 3
      }
    ]
  }
}
```

说明：

- 文件名标识该OTA文件
- otaVer：该OTA文件版本号
- epVer：该子设备当前版本号
- supportOta：该子设备是否支持OTA升级
- needOta：该子设备是否需要升级OTA


---

← [上一页: 4.5.24 EpAddIDev 把搜索到的附近IP网络设备添加到智慧中心](CloudAPI-4.5.24-EpAddIDev-把搜索到的附近IP网络设备添加到智慧中心) | [下一页: 4.5.26 EpMaintOtaTasks 查看或维护智慧中心上的OTA任务列表](ZigBee-4.5.26-EpMaintOtaTasks-查看或维护智慧中心上的OTA任务列表)

[📋 返回目录](Home)