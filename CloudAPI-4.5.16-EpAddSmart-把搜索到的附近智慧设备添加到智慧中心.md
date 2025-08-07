← [上一页: 4.5.15 EpSearchSmart 获取智慧中心搜索到的附近智慧设备](SPOT-4.5.15-EpSearchSmart-获取智慧中心搜索到的附近智慧设备) | [下一页: 4.5.17 EpGetAgtState 获取智慧中心状态](SPOT-4.5.17-EpGetAgtState-获取智慧中心状态)

---

### 4.5.16 EpAddSmart 把搜索到的附近智慧设备添加到智慧中心

#### 4.5.16.1 JSON请求数据格式

| 类型                  | 定义               | 必须 | 描述                                                                                     |
|:--------------------|:-----------------|:---|:---------------------------------------------------------------------------------------|
| Interface Name      | EpAddSmart       |    | 把搜索到的附近智慧设备添加到智慧中心，需要先执行EpSearchSmart操作获取搜索到的附近智慧设备列表，才能执行添加操作。具体请参考EpSearchSmart接口说明。 |
| Partial URL         | api.EpAddSmart   | Y  |                                                                                        |
| Content Type        | application/json | Y  |                                                                                        |
| HTTP Method         | POST             | Y  |                                                                                        |
| **Request Content** | **system**       |    |                                                                                        |
|                     | &emsp;`ver`      | Y  | 1.0                                                                                    |
|                     | &emsp;`lang`     | Y  | en                                                                                     |
|                     | &emsp;`sign`     | Y  | 签名值                                                                                    |
|                     | &emsp;`userid`   | Y  | User ID                                                                                |
|                     | &emsp;`appkey`   | Y  | appkey                                                                                 |
|                     | &emsp;`did`      | O  | (可选)终端唯一id。如果在授权时填入了，此处必须填入相同id                                                        |
|                     | &emsp;`time`     | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒                                                           |
|                     | **method**       | Y  | EpAddSmart                                                                             |
|                     | **params**       |    |                                                                                        |
|                     | &emsp;`agt`      | Y  | 智慧中心ID                                                                                 |
|                     | &emsp;`lsid`     | Y  | 欲添加的智慧设备的LifeSmartUUID，从EpSearchSmart接口返回的智慧设备信息中获取。                                   |
|                     | &emsp;`ip`       | Y  | 欲添加的智慧设备的IP，从EpSearchSmart接口返回的智慧设备信息中获取。                                              |
|                     | &emsp;`name`     | Y  | 欲添加的智慧设备的名称，可以自行命名，并非一定要等于EpSearchSmart接口返回智慧设备的名称。                                    |
|                     | **id**           | Y  | 消息id号                                                                                  |

#### 4.5.16.2 范例

- 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；  
agt为AGT_XXXXXXXX，实际需要填写真实数据；

- 请求地址：svrurl+PartialURL，例如：

`https://api.ilifesmart.com/app/api.EpAddSmart`

##### 请求信息：

```json
{
  "id": 974,
  "method": "EpAddSmart",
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
    "lsid": "A9IAAEJDMzQwMDJGMUY3QQ",
    "ip": "192.168.1.145",
    "name": "CameraByOpenApi"
  }
}
```

##### 签名原始字符串：

```
method:EpAddSmart, agt:AGT_xxxxxxxx,ip:192.168.1.145, lsid:A9IAAEJDMzQwMDJGMUY3QQ,name:CameraByOpenApi, time:1447639497,userid:1111111, usertoken:UsERToKEN_xxxxxxxx, appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_xxxxxxxx
```

##### 回复信息：

```json
{
  "id": 974,
  "code": 0,
  "message": "2d3a"
}
```

##### 返回参数说明：

若执行成功，message属性标识新添加的智慧设备在智慧中心下的"
me”属性值。若该设备已经存在与智慧中心下面，即已经被添加过，则message仍将返回该设备在智慧中心下的"me”属性值。


---

← [上一页: 4.5.15 EpSearchSmart 获取智慧中心搜索到的附近智慧设备](SPOT-4.5.15-EpSearchSmart-获取智慧中心搜索到的附近智慧设备) | [下一页: 4.5.17 EpGetAgtState 获取智慧中心状态](SPOT-4.5.17-EpGetAgtState-获取智慧中心状态)

[📋 返回目录](Home)