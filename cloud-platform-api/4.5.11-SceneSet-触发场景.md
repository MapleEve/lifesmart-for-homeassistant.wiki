← [上一页: 4.5.10 SceneGet 获取场景](CloudAPI-4.5.10-SceneGet-获取场景) | [下一页: 4.5.12 EpUpgradeAgt 升级智慧中心](CloudAPI-4.5.12-EpUpgradeAgt-升级智慧中心)

---

### 4.5.11 SceneSet 触发场景

#### 4.5.11.1 JSON请求数据格式

| 类型                  | 定义               | 必须 | 描述                              |
|:--------------------|:-----------------|:---|:--------------------------------|
| Interface Name      | SceneSet         |    | 触发场景                            |
| Partial URL         | api.SceneSet     | Y  |                                 |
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
|                     | **method**       | Y  | SceneSet                        |
|                     | **params**       |    |                                 |
|                     | &emsp;`agt`      | Y  | 欲查询设备的agt                       |
|                     | &emsp;`id`       | Y  | 欲触发场景的id                        |
|                     | &emsp;`type`     | O  | 场景需要设置的参数名字                     |
|                     | &emsp;`RGBW`     | O  | 场景需要设置的参数值                      |
|                     | **id**           | Y  | 消息id号                           |

#### 4.5.11.2 范例

- 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

agt为AGT_XXXXXXXX，实际需要填写真实数据；

- 请求地址：Svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/api.sceneset`

##### 请求信息：

```json
{
  "id": 974,
  "method": "SceneSet",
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
    "id": "aaaaaaaa"
  }
}
```

##### 签名原始字符串：

```
method:SceneSet, agt:AGT_xxxxxxxx, id:aaaaaaaa, time:1447639497, userid:1111111,usertoken:UsERToKEN_xxxxxxxx,appkey:APPKEY_xxxxxxxx,apptoken:APPTOKEN_xxxxxxxx
```

##### 回复信息：

```json
{
  "id": 974,
  "code": 0,
  "message": "success"
}
```

#### 4.5.11.3 说明

场景的cls主要有如下几种，同时执行场景时需要传入相应的参数：

| cls       | name  | args | value | value描述                              | desc                          |
|:----------|:------|:-----|:------|:-------------------------------------|:------------------------------|
| scene     | 情景模式  | N/A  | N/A   | N/A                                  | -                             |
| groupsw   | 一键开关  | args | type  | 0x81:打开<br/>0x80:关闭                  | 打开或者关闭一组开关/灯泡                 |
| grouphw   | 极速彩灯组 | args | type  | 0x81:打开<br/>0x80:关闭<br/>0xff:设置颜色并开灯 | 设置一组灯泡。此种模式下以广播方式打开/关闭，响应速度更快 |
|           |       |      | RGBW  | 0xfe:设置颜色并关灯<br/>4byte:WRGB          |                               |
| grouprgbw | 彩灯组   | args | type  | 0x81:打开<br/>0x80:关闭<br/>0xff:设置颜色并开灯 | 打开或者关闭一组开关/灯泡                 |
|           |       |      | RGBW  | 0xfe:设置颜色并关灯<br/>4byte:WRGB          |                               |


---

← [上一页: 4.5.10 SceneGet 获取场景](CloudAPI-4.5.10-SceneGet-获取场景) | [下一页: 4.5.12 EpUpgradeAgt 升级智慧中心](CloudAPI-4.5.12-EpUpgradeAgt-升级智慧中心)

[📋 返回目录](Home)