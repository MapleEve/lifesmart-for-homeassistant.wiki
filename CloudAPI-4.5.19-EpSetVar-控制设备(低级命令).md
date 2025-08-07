← [上一页: 4.5.18 EpCmd 控制设备(高级命令)](4.5.18-EpCmd-控制设备(高级命令)) | [下一页: 4.5.20 EpGetAttrs 获取设备扩展属性](CloudAPI-4.5.20-EpGetAttrs-获取设备扩展属性)

---

### 4.5.19 EpSetVar 控制设备(低级命令)

#### 4.5.19.1 JSON请求数据格式

| 类型                  | 定义               | 必须 | 描述                                   |
|:--------------------|:-----------------|:---|:-------------------------------------|
| Interface Name      | EpSetVar         |    | 控制设备(低级命令)                           |
| Partial URL         | api.EpSetVar     | Y  |                                      |
| Content Type        | application/json | Y  |                                      |
| HTTP Method         | POST             | Y  |                                      |
| **Request Content** | **system**       |    |                                      |
|                     | &emsp;`ver`      | Y  | 1.0                                  |
|                     | &emsp;`lang`     | Y  | en                                   |
|                     | &emsp;`sign`     | Y  | 签名值                                  |
|                     | &emsp;`userid`   | Y  | User ID                              |
|                     | &emsp;`appkey`   | Y  | appkey                               |
|                     | &emsp;`did`      | O  | (可选)终端唯一id。如果在授权时填入了，此处必须填入相同id      |
|                     | &emsp;`time`     | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒         |
|                     | **method**       | Y  | EpSetVar                             |
|                     | **params**       |    |                                      |
|                     | &emsp;`agt`      | Y  | 智慧中心ID                               |
|                     | &emsp;`me`       | Y  | 设备ID                                 |
|                     | &emsp;`idx`      | Y  | 索引号Number类型                          |
|                     | &emsp;`cmd`      | Y  | 命令号Number类型                          |
|                     | &emsp;`cmddata`  | Y  | 命令数据，为JSON数组的序列化字符串，JSON数组成员值为Byte类型 |
|                     | **id**           | Y  | 消息id号                                |

#### 4.5.19.2 范例

- 我们假定：appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；

apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；  
agt为AGT_XXXXXXXX，实际需要填写真实数据；

##### 请求地址：

svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/api.Epsetvar`

##### 请求信息：

```json
{
  "id": 974,
  "method": "EpSetVar",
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
    "me": "2e97",
    "idx": 129,
    "cmd": 0,
    "cmddata": "[0, 0, 0]"
  }
}
```

##### 签名原始字符串：

```
method:EpSetVar, agt:AGT_xxxxxxxx,cmd:0, cmddata:[0, 0, 0],idx:129,me:2e97,time:1447639497, userid:1111111,usertoken:UsERToKEN_xxxxxxxx, appkey:APPKEY_xxxxxxxx,apptoken:APPTOKEN_XXXXXXXX
```

##### 回复信息：

```json
{
  "id": 974,
  "code": 0,
  "message": "success"
}
```

EpSetVar命令是低级命令，可以对设备完成一些比较低级别的设置，请严格参考文档描述的指令进行设置，否则设置将不会成功。

当前EpSetVar指令有：

| 指令Directive                              | 设备   | Description                                                                    |
|:-----------------------------------------|:-----|:-------------------------------------------------------------------------------|
| idx: 129<br/>cmd: 0<br/>cmddata: [0,0,0] | 计量插座 | 用于清除计量插座的累计用电量。<br/>注意：清零之后直接去查询累计电量仍然存在，不会马上生效，需要等待下一次变化上报周期到来才会生效，一般需要等待几分钟。 |

注：

指令Directive只列举idx、cmd、cmddata数据值，agt、me参数请填写具体设备的智慧中心Id与设备Id。


---

← [上一页: 4.5.18 EpCmd 控制设备(高级命令)](4.5.18-EpCmd-控制设备(高级命令)) | [下一页: 4.5.20 EpGetAttrs 获取设备扩展属性](CloudAPI-4.5.20-EpGetAttrs-获取设备扩展属性)

[📋 返回目录](Home)