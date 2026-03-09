A pipe network part serving to move fluids from one point to another.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccPressurePipesMgd (in AeccPressurePipesMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public sealed class PressurePipe : PressurePart
```

#### Visual Basic

```
Public NotInheritable Class PressurePipe _
	Inherits PressurePart
```

#### Visual C++

```
public ref class PressurePipe sealed : public PressurePart
```

## Remarks

To make a new pipe a meaningful part of a pipe Network, it must be connected to fittings or other pipes using the ConnectToStructure() or ConnectToPipe() methods.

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
                        Autodesk.Civil.DatabaseServices.PressurePipe\

## See Also

[PressurePipe Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/5dba4b48-e43e-607e-0c35-e7ae1b790571.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
