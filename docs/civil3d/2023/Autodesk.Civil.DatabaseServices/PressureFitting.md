The drawing shape used to represent items such as tees, wyes, elbows and reducers used in utility networks. A fitting connects pipes together to form a pipe network.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccPressurePipesMgd (in AeccPressurePipesMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public sealed class PressureFitting : PressurePart
```

#### Visual Basic

```
Public NotInheritable Class PressureFitting _
	Inherits PressurePart
```

#### Visual C++

```
public ref class PressureFitting sealed : public PressurePart
```

## Remarks

PressureFittings represent physical objects such as tees, wyes, elbows and reducers. A PressureFitting is created by using the AddFitting () method in a PressurePipeNetwork object.

## Inheritance Hierarchy

System.Object\
  System.MarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            Entity\
              Curve\
                Entity\
                  [Autodesk.Civil.DatabaseServices.Entity](Entity.md)\
                    [Autodesk.Civil.DatabaseServices.GeoEntity](GeoEntity.md)\
                      [Autodesk.Civil.DatabaseServices.PressurePart](PressurePart.md)\
                        Autodesk.Civil.DatabaseServices.PressureFitting\

## See Also

[PressureFitting Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/95b69578-0696-1a29-e523-bdf6a0106618.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
