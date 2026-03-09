The GridVolumeSurface class.
This class encapsulates a grid volume surface.

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public sealed class GridVolumeSurface : Surface,
	IGridSurface, IVolumeSurface
```

#### Visual Basic

```
Public NotInheritable Class GridVolumeSurface _
	Inherits Surface _
	Implements IGridSurface, IVolumeSurface
```

#### Visual C++

```
public ref class GridVolumeSurface sealed : public Surface,
	IGridSurface, IVolumeSurface
```

## Remarks

A grid volume surface is a differential surface based on top and bottom surfaces, with grid points on a user-specified grid.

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
                      Autodesk.Civil.DatabaseServices.GridVolumeSurface\

## See Also

[GridVolumeSurface Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/53789489-c981-06f2-074d-5b52c114b851.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
