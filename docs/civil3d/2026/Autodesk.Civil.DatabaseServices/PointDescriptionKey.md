This class encapsulates a point description key.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            DBObject\
              Autodesk.Civil.DatabaseServicesPointDescriptionKey\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class PointDescriptionKey : DBObject
```

#### VB

```
Public Class PointDescriptionKey
	Inherits DBObject
```

#### C++

```
public ref class PointDescriptionKey : public DBObject
```

The PointDescriptionKey type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [ApplyDrawingScale](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/bb92ba7d-edd1-03e6-d06d-deb7400966e8.htm) | Specifies that the drawing scale is used to scale the point symbol when the description key is matched. |
|  | [ApplyFixedLabelRotation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/aa3fede0-b8d5-ff46-a5ff-fcb68acc90de.htm) | Gets or sets a boolean value indicating whether to apply the FixedLabelRotation property to matched points. |
|  | [ApplyFixedMarkerRotation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/47cbfe95-886b-97ac-57ec-634242f37491.htm) | Gets or sets whether to apply the FixedMarkerRotation property to matched points. |
|  | [ApplyFixedScaleFactor](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/27130cb7-d409-bbe3-987e-fdbcbc185a3f.htm) | Gets or sets whether to apply the FixedScaleFactor property to matched points. |
|  | [ApplyLabelRotationParameter](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/601d32e6-e41d-b9f8-9255-f7452dadf709.htm) | Gets or sets whether to apply the LabelRotationParameter property to matched points. |
|  | [ApplyLabelStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/94178a02-5147-2a3d-b70a-f3490eb2a61a.htm) | Gets or sets whether to apply the LabelStyleId property to matched points. |
|  | [ApplyLayerId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/aca59b0c-125f-e00d-ca78-45bcfc2311c6.htm) | Gets or sets whether to apply the LayerId property to matched points. |
|  | [ApplyMarkerRotationParameter](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7c0853b0-f7a2-4013-e4e8-0882c4eee8c2.htm) | Gets or sets whether to apply the MarkerRotationParameter property to matched points. |
|  | [ApplyScaleParameter](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1a7ddb4a-70df-70b2-1616-acdbb3ea5351.htm) | Gets or sets whether to apply the ScaleParameter property to matched points. |
|  | [ApplyScaleXY](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5c514e4c-3848-e73f-745c-a758a96538af.htm) | Specifies that description key scaling is applied to the X-Y axis of a point when the description key is matched. |
|  | [ApplyScaleZ](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/626c5c1a-0403-5cb8-512d-fa3305d59b22.htm) | Specifies that description key scaling is applied to the Z axis of a point when the description key is matched. |
|  | [ApplyStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3de8a2d1-83f2-fbaf-7665-36972328eace.htm) | Gets or sets whether to apply the StyleId property to matched points. |
|  | [Code](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/60738750-ddfc-85ff-115f-9b7959213c89.htm) | Gets or sets the code to select points with this description key during description key matching. |
|  | [FixedLabelRotation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e2a3b40c-43f7-0366-eca1-a1ebe51036d8.htm) | Specifies a fixed rotation used to rotate the point label when the description key is matched. |
|  | [FixedMarkerRotation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/04a07458-0cfe-0c11-3abf-2f523a75aa37.htm) | Specifies a fixed rotation used to rotate the point symbol when the description key is matched. |
|  | [FixedScaleFactor](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d1b21bc5-dc91-fabb-4e60-246384af1ab6.htm) | Specifies a fixed scale, used to scale the point symbol when the description key is matched. |
|  | [Format](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/af6ef7ff-c71a-8490-090a-8417f3a06b9a.htm) | Gets or sets the format of points that match this description key during description key matching. |
|  | [LabelRotationParameter](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c628ff27-7b41-0fdb-5064-cce67d40a054.htm) | Specifies the position (1-9) in the raw description of the parameter containing the value used to rotate the point symbol when the description key is matched. |
|  | [LabelStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0c721b7b-4e7c-5c89-a213-faf80269ac19.htm) | Specifies the point label style to be referenced by a point that is created using the description key. |
|  | [LayerId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8cdeecd3-1dc7-2040-837a-d9203f568e83.htm) | Specifies the layer for the point. |
|  | [MarkerRotationParameter](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b520484e-cdf2-7840-66e3-0bd8ec579e73.htm) | Specifies the position (1-9) in the raw description of the parameter containing the value used to rotate the point symbol when the description key is matched. |
|  | [RotationDirection](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/038b0249-95e9-177b-e4af-a0e60ac8648c.htm) | Specifies whether the values specified for the Rotate Parameter property or the Fixed Rotation property are clockwise angles or counterclockwise angles. |
|  | [ScaleParameter](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/38fd05c9-281d-b9f3-a080-dbc1ba958720.htm) | Specifies the position (1-9) in the raw description of the parameter that contains the value used to scale the point symbol when the description key is matched. |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/432fa6ee-d1de-ff45-ba93-f2825602972c.htm) | Specifies what points match this description key during description key matching. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
