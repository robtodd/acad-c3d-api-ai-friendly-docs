The TinVolumeSurface class.
This class encapsulates a TIN volume surface.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public sealed class TinVolumeSurface : Surface,
	ITinSurface, IVolumeSurface
```

#### Visual Basic

```
Public NotInheritable Class TinVolumeSurface _
	Inherits Surface _
	Implements ITinSurface, IVolumeSurface
```

#### Visual C++

```
public ref class TinVolumeSurface sealed : public Surface,
	ITinSurface, IVolumeSurface
```

## Remarks

A TIN volume surface is a composite surface created from a combination of points in a top (comparison) and base surface,
also known as a differential surface.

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
                    [Autodesk.Civil.DatabaseServices.Surface](Surface.md)\
                      Autodesk.Civil.DatabaseServices.TinVolumeSurface\

## See Also

[TinVolumeSurface Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/56bd45f8-92ce-c1ac-34d0-b63e46947f76.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
