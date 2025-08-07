← [上一页: 4.5.23 EpSearchIDev 获取智慧中心搜索到的附近IP网络设备](CloudAPI-4.5.23-EpSearchIDev-获取智慧中心搜索到的附近IP网络设备) | [下一页: 4.5.25 EpMaintOtaFiles 查看或维护智慧中心上的OTA文件列表](CloudAPI-4.5.25-EpMaintOtaFiles-查看或维护智慧中心上的OTA文件列表)

---

### 4.5.24 EpAddIDev 把搜索到的附近IP网络设备添加到智慧中心

#### 4.5.24.1 JSON请求数据格式

| 类型                  | 定义               | 必须 | 描述                                                                                     |
|:--------------------|:-----------------|:---|:---------------------------------------------------------------------------------------|
| Interface Name      | EpAddIDev        |    | 把搜索到的附近IP网络设备添加到智慧中心，需要先执行EpSearchIDev操作获取搜索到的附近网络设备列表，才能执行添加操作。具体请参考EpSearchIDev接口说明。 |
| Partial URL         | api.EpAddIDev    | Y  |                                                                                        |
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
|                     | **method**       | Y  | EpAddIDev                                                                              |
|                     | **params**       |    |                                                                                        |
|                     | &emsp;`agt`      | Y  | 智慧中心ID                                                                                 |
|                     | &emsp;`uuid`     | Y  | 欲添加的网络设备的uuID，从EpSearchIDev接口返回的网络设备信息中获取。                                             |
|                     | &emsp;`devType`  | Y  | 欲添加的网络设备的设备类型，从EpSearchIDev接口返回的网络设备信息中获取。                                             |
|                     | &emsp;`host`     | Y  | 欲添加的网络设备的Host，从EpSearchIDev接口返回的网络设备信息中获取。                                             |
|                     | &emsp;`port`     | Y  | 欲添加的网络设备的Port，从EpSearchIDev接口返回的网络设备信息中获取。                                             |
|                     | &emsp;`name`     | Y  | 欲添加的网络设备的名称，可以自行命名，并非一定要等于EpSearchIDev接口返回网络设备的名称。                                     |

| | &emsp;`user`       | O |
欲添加的网络设备的登录账号，若用户修改了登录账号，则这里必须填写修改的登录账号，否则智慧中心将不能正确连接网络设备。若用户没有修改登录账号则根据EpSearchIDev接口返回的信息，填写缺省登录账号(
defUser)，若搜索接口没有返回缺省登录账号，则可以不填写。 |
| | &emsp;`pwd`        | O |
欲添加的网络设备的登录密码，若用户修改了登录密码，则这里必须填写修改的登录密码，否则智慧中心将不能正确连接网络设备。若用户没有修改登录密码则根据EpSearchIDev接口返回的信息，填写缺省登录密码(
defPwd)，若搜索接口没有返回缺省登录密码，则可以不填写。 |
| | **id**             | Y | 消息id号 |

#### 4.5.24.2 范例

- 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；  
agt为AGT_XXXXXXXX，实际需要填写真实数据；

请求地址：svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/api.EpAddIDev`

##### 请求信息：

```json
{
  "id": 974,
  "method": "EpAddIDev",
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
    "uuid": "4d756c74-694d-xxxx-xxxx-xxxxxxxxxxxx",
    "devType": "iControl:iCamera2",
    "host": "192.168.1.222",
    "port": 443,
    "name": "iCamera2BB",
    "user": "administrator",
    "pwd": ""
  }
}
```

##### 签名原始字符串：

```
method:EpAddIDev, agt:AGT_xxxxxxxx, devType:iControl:iCamera2,host:192.168.1.222,name:iCamera2BB,port:443,pwd:,user:administrator,uuid:4d756c74-694d-xxxx-xxxxxxxxxxxxxxxx,time:1447639497,userid:1111111,usertoken:UsERToKEN_xxxxxxxx,appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_xxxxxxxx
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

← [上一页: 4.5.23 EpSearchIDev 获取智慧中心搜索到的附近IP网络设备](CloudAPI-4.5.23-EpSearchIDev-获取智慧中心搜索到的附近IP网络设备) | [下一页: 4.5.25 EpMaintOtaFiles 查看或维护智慧中心上的OTA文件列表](CloudAPI-4.5.25-EpMaintOtaFiles-查看或维护智慧中心上的OTA文件列表)

[📋 返回目录](Home)