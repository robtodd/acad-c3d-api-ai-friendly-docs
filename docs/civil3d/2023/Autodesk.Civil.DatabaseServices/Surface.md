The base class for TIN and grid surfaces and volume surfaces.
This class exposes the methods and properties common to TIN and grid surfaces,

**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.5.3784.0

## Syntax

#### C#

```
public class Surface : Entity
```

#### Visual Basic

```
Public Class Surface _
	Inherits Entity
```

#### Visual C++

```
public ref class Surface : public Entity
```

## Remarks

A surface is a three-dimensional geometric representation of an area of land, or, in the case of volume surfaces, is a difference or composite between two surface areas.
A surface can be made up of triangles (TIN) or grids, which are created when the points that make up the surface data are connected.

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
                    Autodesk.Civil.DatabaseServices.Surface\
                      [Autodesk.Civil.DatabaseServices.GridSurface](GridSurface.md)\
                      [Autodesk.Civil.DatabaseServices.GridVolumeSurface](GridVolumeSurface.md)\
                      [Autodesk.Civil.DatabaseServices.TinSurface](TinSurface.md)\
                      [Autodesk.Civil.DatabaseServices.TinVolumeSurface](TinVolumeSurface.md)\

## See Also

[Surface Members](https://help.autodesk.com/cloudhelp/2023/ENU/Civil3D-API/files/html/920bd60e-abec-8757-d031-b9acc5d4753a.htm)

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
