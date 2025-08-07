← [上一页: 4.5.7 EpGet 获取指定设备信息](CloudAPI-4.5.7-EpGet-获取指定设备信息) | [下一页: **提示：** 如何修改设备、IO口、智慧中心的名称？](../zigbee-api/提示-如何修改设备IO口智慧中心的名称)

---

### 4.5.8 EpSet 控制设备

#### 4.5.8.1 JSON请求数据格式

| 类型                  | 定义                  | 必须 | 描述                                                                          |
|:--------------------|:--------------------|:---|:----------------------------------------------------------------------------|
| Interface Name      | EpSet               |    | 控制设备                                                                        |
| Partial URL         | api.EpSet           | Y  |                                                                             |
| Content Type        | application/json    | Y  |                                                                             |
| HTTP Method         | POST                | Y  |                                                                             |
| **Request Content** | **system**          |    |                                                                             |
|                     | &emsp;`ver`         | Y  | 1.0                                                                         |
|                     | &emsp;`lang`        | Y  | en                                                                          |
|                     | &emsp;`sign`        | Y  | 签名值                                                                         |
|                     | &emsp;`userid`      | Y  | User ID                                                                     |
|                     | &emsp;`appkey`      | Y  | appkey                                                                      |
|                     | &emsp;`did`         | O  | (可选)终端唯一id。如果在授权时填入了，此处必须填入相同id                                             |
|                     | &emsp;`time`        | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒                                                |
|                     | **method**          | Y  | EpSet                                                                       |
|                     | **params**          |    |                                                                             |
|                     | &emsp;`agt`         | Y  | 欲设置设备的agt，为EpGetAll返回时信息                                                    |
|                     | &emsp;`me`          | Y  | 欲设置设备me，为EpGetAll返回时信息                                                      |
|                     | &emsp;`...`         | Y  | 根据不同设备传入不同参数，具体请见"智慧设备设置属性定义"                                               |
|                     | &emsp;`tag`         | O  | 控制设备的自定义标记串，可以不填写                                                           |
|                     | &emsp;`nonvolatile` | N  | 是否需要掉电后数据不丢失的设置。等于1表示需要。注意：仅有部分设备的属性支持这个功能。                                 |
|                     | &emsp;`bandResult`  | O  | 是否在命令执行完之后在回应(Response)消息里面携带IO口最新配置。等于1表示需要。注意：可能存在部分设备在执行完之后不支持返回IO口最新配置。 |
|                     | **id**              | Y  | 消息id号                                                                       |

#### 4.5.8.2 范例

-

我们假定：appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

- 请求地址：svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/api.Epset`

##### 请求信息：

```json
{
  "id": 191,
  "method": "EpSet",
  "system": {
    "ver": "1.0",
    "lang": "en",
    "userid": "1111111",
    "appkey": "APPKEY_xxxxxxxx",
    "time": 1447640772,
    "sign": "SIGN_xxxxxxxx"
  },
  "params": {
    "agt": "A3EAAABdADQQRzMONjg5NA",
    "me": "2832",
    "idx": "RGBW",
    "type": 128,
    "val": 0,
    "tag": "m"
  }
}
```

##### 签名原始字符串：

```
method:EpSet, agt:A3EAAABdADQQRzMoNjg5NA,idx:RGBW,me:2832, tag:m, type:128, val:0, time:1447640772, userid:1111111, usertoken:UsERToKEN_xxxxxxxx,appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_xxxxxxxx
```

##### 回复信息：

```json
{
  "id": 191,
  "code": 0,
  "message": "success"
}
```


---

← [上一页: 4.5.7 EpGet 获取指定设备信息](CloudAPI-4.5.7-EpGet-获取指定设备信息) | [下一页: **提示：** 如何修改设备、IO口、智慧中心的名称？](../zigbee-api/提示-如何修改设备IO口智慧中心的名称)

[📋 返回目录](Home)