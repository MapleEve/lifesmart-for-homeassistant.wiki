← [上一页: 4.5.16 EpAddSmart 把搜索到的附近智慧设备添加到智慧中心](CloudAPI-4.5.16-EpAddSmart-把搜索到的附近智慧设备添加到智慧中心) | [下一页: 4.5.18 EpCmd 控制设备(高级命令)](4.5.18-EpCmd-控制设备(高级命令))

---

### 4.5.17 EpGetAgtState 获取智慧中心状态

#### 4.5.17.1 JSON请求数据格式

| 类型                  | 定义                | 必须 | 描述                              |
|:--------------------|:------------------|:---|:--------------------------------|
| Interface Name      | EpGetAgtState     |    | 获取智慧中心状态                        |
| Partial URL         | api.EpGetAgtState | Y  |                                 |
| Content Type        | application/json  | Y  |                                 |
| HTTP Method         | POST              | Y  |                                 |
| **Request Content** | **system**        |    |                                 |
|                     | &emsp;`ver`       | Y  | 1.0                             |
|                     | &emsp;`lang`      | Y  | en                              |
|                     | &emsp;`sign`      | Y  | 签名值                             |
|                     | &emsp;`userid`    | Y  | User ID                         |
|                     | &emsp;`appkey`    | Y  | appkey                          |
|                     | &emsp;`did`       | O  | (可选)终端唯一id。如果在授权时填入了，此处必须填入相同id |
|                     | &emsp;`time`      | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒    |
|                     | **method**        | Y  | EpGetAgtState                   |
|                     | **params**        |    |                                 |
|                     | &emsp;`agt`       | Y  | 智慧设备ID                          |
|                     | **id**            | Y  | 消息id号                           |

#### 4.5.17.2 范例

- 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；  
agt为AGT_XXXXXXXX，实际需要填写真实数据；

- 请求地址：

svrurl+PartialURL，例如：

`https://api.ilifesmart.com/app/api.EpGetAgtstate`

##### 请求信息：

```json
{
  "id": 974,
  "method": "EpGetAgtState",
  "system": {
    "ver": "1.0",
    "lang": "en",
    "userid": "1111111",
    "appkey": "APPKEY_xxxxxxxx",
    "time": 1447639497,
    "sign": "SIGN_xxxxxxxx"
  },
  "params": {
    "agt": "AGT_xxxxxxxx"
  }
}
```

##### 签名原始字符串：

```
method:EpGetAgtState, agt:AGT_xxxxxxxx, time:1447639497, userid:1111111,usertoken:UsERToKEN_xxxxxxxx, appkey:APPKEY_xxxxxxxx,apptoken:APPTOKEN_XXXXXXXX
```

##### 回复信息：

```json
{
  "id": 974,
  "code": 0,
  "message": {
    "state": 2,
    "agt_ver": "1.0.68p8",
    "name": "智慧中心MINIv2"
  }
}
```

##### 返回参数说明：

智慧设备指拥有独立工作能力的设备，例如智慧中心，MINI智慧中心，以及Wi-Fi类独立工作设备，例如超级碗SPOT，摄像头等。

智慧设备有三种状态，其值描述如下：

- 0：离线(offline)；
- 1：正在初始化(initializing)；
- 2：工作正常(normal)；

正在初始化一般发生在添加智慧设置的过程中，智慧设备已经被添加到账号中，但还没有完成初始化。


---

← [上一页: 4.5.16 EpAddSmart 把搜索到的附近智慧设备添加到智慧中心](CloudAPI-4.5.16-EpAddSmart-把搜索到的附近智慧设备添加到智慧中心) | [下一页: 4.5.18 EpCmd 控制设备(高级命令)](4.5.18-EpCmd-控制设备(高级命令))

[📋 返回目录](Home)