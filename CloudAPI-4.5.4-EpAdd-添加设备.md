← [上一页: 4.5.3 EpGetAllAgts 获取所有智慧中心](CloudAPI-4.5.3-EpGetAllAgts-获取所有智慧中心) | [下一页: 多功能(CUBE)环境感应器](多功能(CUBE)环境感应器)

---

### 4.5.4 EpAdd 添加设备

#### 4.5.4.1 JSON请求数据格式

| 类型                  | 定义               | 必须 | 描述                                               |
|:--------------------|:-----------------|:---|:-------------------------------------------------|
| Interface Name      | EpAdd            |    | 添加射频设备                                           |
| Partial URL         | api.EpAdd        | Y  |                                                  |
| Content Type        | application/json | Y  |                                                  |
| HTTP Method         | POST             | Y  |                                                  |
| **Request Content** | **system**       |    |                                                  |
|                     | &emsp;`ver`      | Y  | 1.0                                              |
|                     | &emsp;`lang`     | Y  | en                                               |
|                     | &emsp;`sign`     | Y  | 签名值                                              |
|                     | &emsp;`userid`   | Y  | User ID                                          |
|                     | &emsp;`appkey`   | Y  | appkey                                           |
|                     | &emsp;`did`      | O  | (可选)终端唯一id。如果在授权时填入了，此处必须填入相同id                  |
|                     | &emsp;`time`     | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒                     |
|                     | **method**       | Y  | EpAdd                                            |
|                     | **params**       |    |                                                  |
|                     | &emsp;`agt`      | Y  | 智慧中心Id，为EpGetAllAgts返回时信息                        |
|                     | &emsp;`optarg`   | O  | 添加设备额外参数，这是一个可选的、高级的选项。见后面描述。数据类型是JSON对象的序列化字符串。 |
|                     | **id**           | Y  | 消息id号                                            |

说明：射频设备需要添加到智慧中心才能工作，射频设备添加的时候需要对码，使得待添加的设备与智慧中心都进入相应通道，识别匹配到对方才算完成。对码过程有个超时时间，时间定义缺省是20秒，因此需要把握好时间，使得字设备进入对码状态与调用EpAdd命令的时间间隔尽可能的短。

#### 4.5.4.2 范例

-

我们假定：appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

请求地址：Svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/api.EpAdd`

##### 请求信息：

```json
{
  "id": 829,
  "method": "EpAdd",
  "system": {
    "ver": "1.0",
    "lang": "en",
    "userid": "1111111",
    "appkey": "APPKEY_xxxxxxxx",
    "time": 1447643442,
    "sign": "SIGN_xxxxxxxx"
  },
  "params": {
    "agt": "A3EAAABdADQQxxxxxxxxxx"
  }
}
```

##### 签名原始字符串：

```
method:EpAdd, agt:A3EAAABdADQQxxxxxxxxxx, time:1447643442,userid:1111111,usertoken:UsERToKEN_xxxxxxxx, appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_XXXXXXXX
```

##### 回复信息：

```json
{
  "id": 829,
  "code": 0,
  "message": {
    "me": "271c"
  }
}
```

说明：返回message.me属性指明新添加设备的me属性。

#### 4.5.4.3 optarg 参数说明

optarg参数是添加设备的额外参数，一般情况下，不使用该参数已经可以很好的工作，但对于有些设备，为了实现灵活的定制，可以使用该参数。  
该参数与设备类型息息相关，不同的设备有不同的参数，如果设备没有额外参数，则将忽略该参数的值。当前可用的额外参数有如下： -


---

← [上一页: 4.5.3 EpGetAllAgts 获取所有智慧中心](CloudAPI-4.5.3-EpGetAllAgts-获取所有智慧中心) | [下一页: 多功能(CUBE)环境感应器](多功能(CUBE)环境感应器)

[📋 返回目录](Home)