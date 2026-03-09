This class encapsulates a Triangle Irregular Network (TIN) surface.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public sealed class TinSurface : Surface,
	ITinSurface, ITerrainSurface
```

#### Visual Basic

```
Public NotInheritable Class TinSurface _
	Inherits Surface _
	Implements ITinSurface, ITerrainSurface
```

#### Visual C++

```
public ref class TinSurface sealed : public Surface,
	ITinSurface, ITerrainSurface
```

## Remarks

A TIN surface is formed by triangulating an arbitrary set of points.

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
                      Autodesk.Civil.DatabaseServices.TinSurface\

## See Also

[TinSurface Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/4e017e9d-6750-968c-3470-0c4b9dba101a.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
