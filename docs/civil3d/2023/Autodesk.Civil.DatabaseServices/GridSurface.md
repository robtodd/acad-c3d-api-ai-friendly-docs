This class encapsulates a GridSurface.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public sealed class GridSurface : Surface,
	IGridSurface, ITerrainSurface
```

#### Visual Basic

```
Public NotInheritable Class GridSurface _
	Inherits Surface _
	Implements IGridSurface, ITerrainSurface
```

#### Visual C++

```
public ref class GridSurface sealed : public Surface,
	IGridSurface, ITerrainSurface
```

## Remarks

A grid surface is made up from points that lie on a regular grid, for example Digital Elevation Models (DEMs).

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
                      Autodesk.Civil.DatabaseServices.GridSurface\

## See Also

[GridSurface Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/17f74c09-64f2-39b0-5744-415c1ac8bdf6.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
