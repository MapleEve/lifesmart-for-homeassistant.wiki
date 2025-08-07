← [上一页: 4.5.20 EpGetAttrs 获取设备扩展属性](CloudAPI-4.5.20-EpGetAttrs-获取设备扩展属性) | [下一页: 4.5.22 EpBatchSet 批量快速设置多个设备属性](CloudAPI-4.5.22-EpBatchSet-批量快速设置多个设备属性)

---

### 4.5.21 EpTestRssi 测试射频设备信号强度

#### 4.5.21.1 JSON请求数据格式

| 类型                  | 定义               | 必须 | 描述                              |
|:--------------------|:-----------------|:---|:--------------------------------|
| Interface Name      | EpTestRssi       |    | 测试射频设备信号强度                      |
| Partial URL         | api.EpTestRssi   | Y  |                                 |
| Content Type        | application/json | Y  |                                 |
| HTTP Method         | POST             | Y  |                                 |
| **Request Content** | **system**       |    |                                 |
|                     | &emsp;`ver`      | Y  | 1.0                             |
|                     | &emsp;`lang`     | Y  | en                              |
|                     | &emsp;`sign`     | Y  | 签名值                             |
|                     | &emsp;`userid`   | Y  | User ID                         |
|                     | &emsp;`appkey`   | Y  | appkey                          |
|                     | &emsp;`did`      | O  | (可选)终端唯一id。如果在授权时填入了，此处必须填入相同id |
|                     | &emsp;`time`     | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒    |
|                     | **method**       | Y  | EpTestRssi                      |
|                     | **params**       |    |                                 |
|                     | &emsp;`agt`      | Y  | 智慧中心ID                          |
|                     | &emsp;`me`       | N  | 设备ID，如果设备ID为空，则表示测试智慧中心的射频信号强度  |
|                     | &emsp;`args`     | N  | 扩展属性，为JSON对象的序列化字符串，当前不需要填写     |
|                     | **id**           | Y  | 消息id号                           |

该接口获取测试射频设备的信号强度，它仅仅用于现场环境的调试与维护，并非正常使用场景下的接口。

#### 4.5.21.2 范例

- 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；  
agt为AGT_XXXXXXXX，实际需要填写真实数据； ■

- 请求地址：svrurl+PartialURL，例如：

`https://api.ilifesmart.com/app/api.EpTestRssi`

##### 请求信息：

```json
{
  "id": 974,
  "method": "EpTestRssi",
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
    "me": "2e97"
  }
}
```

##### 签名原始字符串：

```
method:EpTestRssi, agt:AGT_xxxxxxxx,me:2e97, time:1447639497,userid:1111111,usertoken:UsERToKEN_xxxxxxxx,appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_XXXXXXXX
```

##### 回复信息：

```json
{
  "id": 974,
  "code": 0,
  "message": {
    "dbm": {
      "back_noise_threshold": -99,
      "back_noise": -114,
      "recv": -19,
      "send": -30
    },
    "rssi": {
      "back_noise_threshold": 70,
      "back_noise": 40,
      "recv": 231,
      "send": 208
    }
  }
}
```

- 返回数据说明：dbm即是分贝毫瓦。其值为负数，越接近-0则表明信号越好。

- dbm.recv:接收方向的射频信号强度，智慧中心=>设备
- dbm.send:发送方向的射频信号强度，设备=>智慧中心
- dbm.back_noise：背景噪音，其值越小(越远离-0)则说明背景噪音越小
- dbm.back_noise_threshold:背噪门限，当back_noise的值大于背噪门限，说明现场环境恶劣，已经影响射频设备正常的通信。

rssi即是接收信号强度指示，其值为正数，越大则表明信号越好。

- rssi.recv:接收向的射频信号强度，智慧中心=>设备
- rssi.send:发送方向的射频信号强度，设备=>智慧中心
- rssi.back_noise：背景噪音，其值越小则说明背景噪音越小
- rssi.back_noise_threshold:背噪门限，当back_noise的值大于背噪门限，说明现场环境恶劣，已经影响射频设备正常的通信。

提示：当执行测试智慧中心信号强度，也即me属性为空的时候，返回的属性为{back_noise"，"back_noise_threshold","
signal}signal属性指明智慧中心当前的射频信号强度。其值越大说明智慧中心射频信号越好。

**提示：是否所有的射频设备都支持检测？**

只有支持命令下发的射频设备，例如开关、插座才支持射频信号检测，对于主动上报事件的射频设备，例如温湿度感应器、动态感应器等，由于没有命令下发接口，因此不能执行射频信号检测。查看它们的射频信息可以使用EpGetAll/EpGet命令返回的IHeart、IDbm属性。EpGetAll/EpGet命令返回的IDbm数组指示设备侧的dbm.send属性，即设备发送方向的射频信号强度。


---

← [上一页: 4.5.20 EpGetAttrs 获取设备扩展属性](CloudAPI-4.5.20-EpGetAttrs-获取设备扩展属性) | [下一页: 4.5.22 EpBatchSet 批量快速设置多个设备属性](CloudAPI-4.5.22-EpBatchSet-批量快速设置多个设备属性)

[📋 返回目录](Home)