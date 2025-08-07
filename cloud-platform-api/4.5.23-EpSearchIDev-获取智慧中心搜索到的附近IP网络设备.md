← [上一页: 4.5.22 EpBatchSet 批量快速设置多个设备属性](CloudAPI-4.5.22-EpBatchSet-批量快速设置多个设备属性) | [下一页: 4.5.24 EpAddIDev 把搜索到的附近IP网络设备添加到智慧中心](CloudAPI-4.5.24-EpAddIDev-把搜索到的附近IP网络设备添加到智慧中心)

---

### 4.5.23 EpSearchIDev 获取智慧中心搜索到的附近IP网络设备

#### 4.5.23.1 JSON请求数据格式

| 类型                  | 定义               | 必须 | 描述                                                                                                      |
|:--------------------|:-----------------|:---|:--------------------------------------------------------------------------------------------------------|
| Interface Name      | EpSearchIDev     |    | 获取智慧中心搜索到的附近其它IP网络设备。当需要把其它wi-Fi类网络设备，例如IP摄像头加入到智慧中心下面，需要先执行这个接口，再调用EpAddIDev接口把搜索到的wi-Fi网络设备添加到智慧中心下面。 |
| Partial URL         | api.EpSearchIDev | Y  |                                                                                                         |
| Content Type        | application/json | Y  |                                                                                                         |
| HTTP Method         | POST             | Y  |                                                                                                         |
| **Request Content** | **system**       |    |                                                                                                         |
|                     | &emsp;`ver`      | Y  | 1.0                                                                                                     |
|                     | &emsp;`lang`     | Y  | en                                                                                                      |
|                     | &emsp;`sign`     | Y  | 签名值                                                                                                     |
|                     | &emsp;`userid`   | Y  | User ID                                                                                                 |
|                     | &emsp;`appkey`   | Y  | appkey                                                                                                  |
|                     | &emsp;`did`      | O  | (可选)终端唯一id。如果在授权时填入了，此处必须填入相同id                                                                         |
|                     | &emsp;`time`     | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒                                                                            |
|                     | **method**       | Y  | EpSearchIDev                                                                                            |
|                     | **params**       |    |                                                                                                         |
|                     | &emsp;`agt`      | Y  | 欲查询的智慧中心ID                                                                                              |
|                     | &emsp;`mode`     | Y  | 查询模式，可以填写："notexist"/"auto"。"notexist"表示仅返回搜索到的还未添加到智慧中心下面的附近网络设备；"auto"表示返回所有搜索到的附近网络设备                |
|                     | **id**           | Y  | 消息id号                                                                                                   |

#### 4.5.23.2 范例

- 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；  
agt为AGT_XXXXXXXX，实际需要填写真实数据；

- 请求地址：svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/api.EpsearchIDev`

##### 请求信息：

```json
{
  "id": 974,
  "method": "EpSearchIDev",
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
    "mode": "notexist"
  }
}
```

##### 签名原始字符串：

```
method:EpSearchIDev,agt:AGT_xxxxxxxx,mode:notexist,time:1447639497,userid:1111111,usertoken:UsERToKEN_xxxxxxxx, appkey:APPKEY_XXXXXXXX, apptoken:APPTOKEN_XXXXXXXX
```

##### 回复信息：

```json
{
  "id": 974,
  "code": 0,
  "message": [
    {
      "uuid": "4d756c74-694d-xxxx-xxxx-xxxxxxxxxxxx",
      "devid": "4d756c74-694d-xxxx-xxxx-xxxxxxxxxxxx",
      "devType": "icontrol:iCamera2",
      "name": "iCamera2",
      "host": "192.168.1.222",
      "port": 443,
      "ttl": 0,
      "auth": "Basic",
      "defuser": "administrator",
      "defPwd": "",
      "exinfo": "<?xml version=\"1.0\" encoding=\"UTF8\" ?><DeviceInfo version=\"1.0\"><deviceName>iCamera2F97A2A</deviceName><deviceID>xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx</deviceID><manufacturer>iControl</manufacturer><model>iCamera2</model><serialNumber>1612AXN000294</serialNumber><macAddress>b4:a5:ef:f9:7a:2a</macAddress><firmwareVersion>3.0.01.40</firmwareVersion><firmwareReleasedDate>Jul 21,2016</firmwareReleasedDate><bootVersion>l.l1</bootVersion><bootReleasedDate>Jul 21,2016</bootReleasedDate><rescueVersion>3.0.01.40</rescueVersion><hardwareVersion>l</hardwareVersion><apiVersion>3.3</apiVersion></DeviceInfo>",
      "dhcp": true
    }
  ]
}
```

##### 返回参数说明：

- uuid 搜索到的网络设备的uuID;
- devType搜索到的网络设备的类型；
- name 搜索到的网络设备的名称；
- host搜索到的网络设备的Host地址；
- port搜索到的网络设备的主机端口号；
- ttl搜索过程的TTL条数，可用户诊断网络；
- defUser搜索到的网络设备的缺省登录账号；
- defPwd 搜索到的网络设备的缺省登录账号密码；
- exinfo搜索到的网络设备的扩展信息； -

**注意：**

1. 并非所有的设备都会包含exinfo信息，这个与设备类型相关；
2. 若智慧中心刚刚启动或者IP设备刚刚加入本地网络中，智慧中心可能还未及时获取到设备的扩展信息，这个时候若获取不到exinfo信息，需要等待片刻再次调用该接口获取搜索信息；
3. 对于iCamera 设备，若设备的密码已经变更，不再是初始密码，由于没有权限，我们将获取不到设备的扩展信息，这个时候exinfo将为错误信息；
4. 为了保持兼容性，接口并不解析exinfo内容，当前exinfo包含的是查询获取的完整信息，需要使用者自行从中解析出需要关注的信息；
5. 对于不支持扩展信息的设备，exinfo可能为空或者是长度为0的字符串；


---

← [上一页: 4.5.22 EpBatchSet 批量快速设置多个设备属性](CloudAPI-4.5.22-EpBatchSet-批量快速设置多个设备属性) | [下一页: 4.5.24 EpAddIDev 把搜索到的附近IP网络设备添加到智慧中心](CloudAPI-4.5.24-EpAddIDev-把搜索到的附近IP网络设备添加到智慧中心)

[📋 返回目录](Home)