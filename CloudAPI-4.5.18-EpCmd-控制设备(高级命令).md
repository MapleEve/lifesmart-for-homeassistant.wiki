← [上一页: 4.5.17 EpGetAgtState 获取智慧中心状态](SPOT-4.5.17-EpGetAgtState-获取智慧中心状态) | [下一页: 4.5.19 EpSetVar 控制设备(低级命令)](4.5.19-EpSetVar-控制设备(低级命令))

---

### 4.5.18 EpCmd 控制设备(高级命令)

#### 4.5.18.1 JSON请求数据格式

| 类型                  | 定义               | 必须 | 描述                              |
|:--------------------|:-----------------|:---|:--------------------------------|
| Interface Name      | EpCmd            |    | 控制设备(高级命令)                      |
| Partial URL         | api.EpCmd        | Y  |                                 |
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
|                     | **method**       | Y  | EpCmd                           |
|                     | **params**       |    |                                 |
|                     | &emsp;`agt`      | Y  | 智慧中心ID                          |
|                     | &emsp;`me`       | Y  | 设备ID                            |
|                     | &emsp;`cmd`      | Y  | 命令                              |
|                     | &emsp;`cmdargs`  | O  | 命令参数，为JSON格式对象的序列化字符串           |
|                     | **id**           | Y  | 消息id号                           |

#### 4.5.18.2 范例

- 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据：

sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；  
agt为AGT_XXXXXXXX，实际需要填写真实数据；

- 请求地址：svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/api.Epcmd`

##### 请求信息：

```json
{
  "id": 974,
  "method": "EpCmd",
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
    "cmd": "audio",
    "cmdargs": "{\"adcmd\": \"play\", \"id\": 5, \"opt\": {\"vol\": 95, \"loop\": 2, \"clear\": true}}"
  }
}
```

##### 签名原始字符串：

```
method:EpCmd, agt:AGT_xxxxxxxx,cmd:audio,cmdargs:{"adcmd": "play", "id":5, "opt":{"vol": 95, "loop": 2, "clear": true}},me:2e97, time:1447639497,userid:1111111,usertoken:UsERToKEN_xxxxxxxx,appkey:APPKEY_xxxxxxxx,apptoken:APPTOKEN_xxxxxxxx
```

##### 回复信息：

```json
{
  "id": 974,
  "code": 0,
  "message": "success"
}
```

EpSet命令一般用于控制设备的属性，属性可以是一个或者多个，但缺乏灵活，对于一些复杂的或者特殊的指令可以使用EpCmd，它一般用于复合指令，作用于一个设备，并且设备端还可以对某些指令进行特殊处理，因此功能要比EpSet命令强大。当前EpCmd指令有：

- 报警器播放语音指令；
- 云视·户外摄像头声光警报；

具体的指令如下：

| 指令Directive                                                                                                                                                                                                                                                                                                  | 设备                        | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|:-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|:--------------------------|:--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| cmd:"audio"<br/>cmdargs: {<br/>&emsp;adcmd:"play",<br/>&emsp;id:5,<br/>&emsp;opt:{<br/>&emsp;&emsp;vol: 95,<br/>&emsp;&emsp;loop: 2,<br/>&emsp;&emsp;clear: true,<br/>&emsp;&emsp;led: true,<br/>&emsp;&emsp;mute: false<br/>&emsp;}<br/>}<br/><br/>cmd:"audio"<br/>cmdargs: {<br/>&emsp;adcmd: "stop"<br/>} | 智慧中心(MINI)设备<br/>云视·户外摄像头 | 用于控制智慧中心(MINI)设备的报警音播放。<br/>cmd参数请务必填写"audio"；<br/>cmdargs参数是JSON对象的序列化字符串。<br/>其内容如下：<br/>• adcmd指明动作类型，有如下值：<br/>&emsp;"play"：开启声音播放<br/>&emsp;"stop"：停止声音播放<br/>&emsp;若为停止声音播放，则不需要其它参数。<br/>• id指明播放的声音序号，当前一共有7个声音序号，其值取值为：[1,7]。<br/>• opt是操作选项，对于play动作类型来说，有如下属性：<br/>&emsp;vol：指明播放的音量，其取值范围为：[50,100]，值越大声音越响。<br/>&emsp;loop：指明播放的次数。<br/>&emsp;clear：指明是否清除正在播放的声音，开启本次新的声音播放，若值为false则原先正在播放的声音会与新的声音一起播放。<br/>&emsp;led：是否开启户外摄像头LED闪烁警报。<br/>&emsp;mute：是否静音，一般与led一起使用，若想只开启LED闪烁而没有声音警报，则可以设置该参数为true。<br/>注：led与mute参数是云视·户外摄像头才有的属性。 |


---

← [上一页: 4.5.17 EpGetAgtState 获取智慧中心状态](SPOT-4.5.17-EpGetAgtState-获取智慧中心状态) | [下一页: 4.5.19 EpSetVar 控制设备(低级命令)](4.5.19-EpSetVar-控制设备(低级命令))

[📋 返回目录](Home)