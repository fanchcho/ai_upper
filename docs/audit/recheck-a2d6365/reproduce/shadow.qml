import QtQuick
import "../../app/src/qml" as Prod
Rectangle {width:640;height:450;color:"#8f8f8f";Component.onCompleted:Prod.Theme.dark=false
Prod.SoftShadow {target:card}
Rectangle {id:card;x:101;y:51;width:440;height:320;radius:12;color:"white"}
Rectangle {x:10;y:10;width:40;height:40;color:Qt.rgba(0,0,0,.12)} }