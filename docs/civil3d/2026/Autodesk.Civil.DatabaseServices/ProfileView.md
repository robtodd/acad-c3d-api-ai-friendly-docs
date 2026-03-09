Manages the graphic display of profile data objects within a drawing.
A ProfileView is used to display one or more profiles for a horizontal alignment.
You can configure data bands and profile annotations in a ProfileView to make it clearer or more informative for the user.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            Entity\
              Curve\
                Entity\
                  [Autodesk.Civil.DatabaseServicesEntity](Entity.md)\
                    [Autodesk.Civil.DatabaseServicesGeoEntity](GeoEntity.md)\
                      [Autodesk.Civil.DatabaseServicesGraph](Graph.md)\
                        Autodesk.Civil.DatabaseServicesProfileView\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class ProfileView : Graph
```

#### VB

```
Public NotInheritable Class ProfileView
	Inherits Graph
```

#### C++

```
public ref class ProfileView sealed : public Graph
```

The ProfileView type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [AlignmentId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/898cf316-b9b8-f185-02fa-3d3e68498efa.htm) | Gets the object id of the alignment from which the profile view was created. |
|  | [AlignmentName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a48ae6c0-3244-ed9d-75f3-669507b9f4c2.htm) | Gets the name of the alignment from which the profile view was created. |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6c8eb140-7eee-7c6f-e283-52289fa12db1.htm) | Gets the Application. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [Bands](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b16ae0e-3907-ad50-1d4c-1ea5738779d9.htm) | Gets the collection of the data band sets for the profile view. |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/751d9a84-e54f-fe00-8ed3-fcd5e0a052f1.htm) | Gets or sets the Entity object's description.  (Inherited from [Entity](Entity.md)) |
|  | [DisplayName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2629052f-fc61-f600-baa0-f5bc5ba3e4c7.htm) | Gets the Entity object's display name.  (Inherited from [Entity](Entity.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/af463576-0cf6-322d-27b6-7eb56f9e669f.htm) | Gets the Document. Not currently implemented.  (Inherited from [Entity](Entity.md)) |
|  | [ElevationMax](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ba078ae8-cfae-b7d4-56a8-7007a40a2093.htm) | Gets or sets the maximum elevation of the profile view. |
|  | [ElevationMin](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/94d2c213-f219-e905-1dd9-02851138f831.htm) | Gets or sets the minimum elevation of the profile view. |
|  | [ElevationRangeMode](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d4bbca8b-d6ac-a01d-0418-ab29e2f21f11.htm) | Gets or sets how to specify the vertical range of the profile view. |
|  | [FingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae0e32a3-5a2e-2e79-5ea4-0fb99e170476.htm) | Gets or sets FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [FolderId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b239e15-c3a2-eda5-2a3a-5c9c40d54078.htm) | Gets the folder ObjectId of the Entity Returns ObjectId::Null if the Entity is located in root folder  (Inherited from [Entity](Entity.md)) |
|  | [GraphOverrides](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/50b22842-962e-022c-5aed-5d54474ff81c.htm) | Gets the collection of the profiles that belong to the alignment. |
|  | [HatchAreas](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2dc5d2f5-9935-2995-741b-ebcdbf009721.htm) | Gets the collection of ProfileHatchArea objects in the profile view. Hatch areas are used to highlight cut and fill regions. |
|  | [IsCWSReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/baa311eb-b969-c6a7-36fb-35b50fec725e.htm) | Gets whether the Entity is a Civil Worksharing reference object. A Civil Worksharing reference object is a Civil object shared to Shared Space. It is not editable. But it can be updated to the new version in the Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsCWSSourceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a4314eed-319f-dcb5-71df-2c94f905762a.htm) | Gets whether the Entity is a Civil Worksharing source object. A Civil Worksharing source object is a Civil object shared to Shared Space. It is editable and can be updated to Shared Space.  (Inherited from [Entity](Entity.md)) |
|  | [IsPartialReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/230a34c2-321a-1d9e-410f-6b68cd8b9e00.htm) | Gets whether the surface is partial reference surface.  (Inherited from [Entity](Entity.md)) |
|  | [IsReadOnlyReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b13576f-032f-00cb-6608-e8d296d4aff2.htm) | Gets whether the Entity is a readonly reference object. A readonly reference object is either a data shortcut referece object or a Civil Worksharing reference object.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferencedSourceExisting](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe81e385-4784-0d7e-5f43-62b35e998727.htm) | For reference object (IsReferenceObject == true), it will try to get its source entity while opening a drawing. This indicates whether the reference object has source entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fe937bd1-a2fb-247f-77dd-bc9792126591.htm) | Gets whether the Entity is a reference object. A reference object is located in another drawing, and linked using a data shortcut or Vault. If the entity is native to the current drawing this property returns false; if it is being referenced via data shortcuts or AutoCAD Vault it returns true.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceStale](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/68011554-3b75-81b6-8b4a-d44de36e91c2.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is stale.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceSubObject](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ec05972c-a5c2-60a0-4d73-e1e090481e43.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity is a reference subobject. For example, when iterating through the structure of a pipe network referenced from another drawing, this property is true for each entity.  (Inherited from [Entity](Entity.md)) |
|  | [IsReferenceValid](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/14ccd879-453f-ac71-9ee7-9ea6aa76f24f.htm) | For reference objects (IsReferenceObject == true), gets whether the Entity object's reference is valid.  (Inherited from [Entity](Entity.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/58470582-4e3c-e5af-7ca7-6e63c595c5e9.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [Entity](Entity.md)) |
|  | [Location](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1e9fb618-4201-9021-447e-e133003e3c08.htm) | Gets or sets the location of the graph.  (Inherited from [Graph](Graph.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/124ec750-1b7b-7c09-e65d-5967901a0606.htm) | Gets or sets the Entity object's name.  (Inherited from [Entity](Entity.md)) |
|  | [PipeOverrides](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/25eead99-565e-81d1-c6cb-6cb143705f24.htm) | Gets the collection of the pipes projected to the profile view. |
|  | [ShowToolTip](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c92ebb30-3209-0eb4-00f6-5fe43986f900.htm) | Gets or sets whether to show tooltips for the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [SplitDataLines](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/62b02eb5-39fe-b14c-aff7-5336f14fcda3.htm) | Gets the collection of split data lines. |
|  | [SplitDatumRounding](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9bd1f63c-08cc-de84-13b0-055200b71840.htm) | Gets or sets where to round the vertical split location. |
|  | [SplitHeight](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/79614b3f-f8ba-2d91-63f2-b68f91a46445.htm) | Gets or sets the elevation range for splitting the profile view. |
|  | [SplitProfileView](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cd9fe6f1-6d8f-c894-9d94-ed8f7b65f255.htm) | Gets or sets whether to split the profile view to multiple segments. |
|  | [SplitStationMode](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4d4dde16-d291-6604-5936-374646b2fba9.htm) | Gets or sets the mode to split the profile view. |
|  | [SplitStationRounding](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/635daad7-d86f-8d1a-7cd3-acaa8164ac8d.htm) | Gets or sets where to round the horizontal split location. |
|  | [StationEnd](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f01dfc33-f218-e36d-6f83-8a008bc9966d.htm) | Gets or sets the end station of the profile view. |
|  | [StationRangeMode](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7a33c21f-824d-c489-a2e8-39993ef1335d.htm) | Gets or sets how to specify the horizontal range of the profile view. |
|  | [StationStart](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c800936e-0cb5-8d83-b6c4-416f8d88f59d.htm) | Gets or sets the start station of the profile view. |
|  | [StructureOverrides](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a5ea66ef-5c12-839a-aa67-f18dec1dc41d.htm) | Gets the collection of the structures projected to the profile view. |
|  | [StyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a5677d45-a9e2-db96-2e64-67946ffc8cbf.htm) | Sets the ProfileView's style by ObjectId.  (Overrides [EntityStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8ca3cbb7-8f41-cfb4-e030-d60289478846.htm)) |
|  | [StyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/50216e73-f77c-1c4e-0b7a-8bc64558cf7c.htm) | Sets the ProfileView's style by name.  (Overrides [EntityStyleName](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1b642b40-2d4b-1d6b-ed7d-97cd645ade91.htm)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [ComputeFingerPrint](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cb83fa6b-3ad5-fb58-59d8-b6d75ecc0da9.htm) | Compute FingerPrint of the Entity.  (Inherited from [Entity](Entity.md)) |
|  | [Create(ObjectId, Point3d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9e59a507-b15b-fdaf-94dd-e68a3f192ed1.htm) | Creates a ProfileView from the specified alignment with the default ProfileView name and BandSetStyle. |
|  | [Create(ObjectId, Point3d, SplitProfileViewCreationOptions)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0ad4b5e1-ab0b-4ead-d348-f87c00394b6e.htm) | Creates a split ProfileView from the specified alignment with the default ProfileView name and BandSetStyle. |
|  | [Create(ObjectId, Point3d, StackedProfileViewsCreationOptions)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3fcbca7c-cf64-8dbb-15a1-d28714e8ef15.htm) | Creates stacked ProfileViews from the specified alignment with the default ProfileView name and BandSetStyle. |
|  | [Create(ObjectId, Point3d, StackedProfileViewsCreationOptions, SplitProfileViewCreationOptions)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/827c3b08-6482-3703-770b-6332b94bd742.htm) | Creates stacked split ProfileViews from the specified alignment with the default ProfileView name and BandSetStyle. |
|  | [Create(CivilDocument, String, ObjectId, ObjectId, Point3d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cede8121-17f8-4f45-047c-e92588902490.htm) | **Obsolete.**  Creates a profile view from the specified alignment. |
|  | [Create(CivilDocument, String, String, String, Point3d)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/93f919b2-68df-d6a8-af72-48f8ea9e293b.htm) | **Obsolete.**  Creates a profile view from the specified alignment. |
|  | [Create(ObjectId, Point3d, String, ObjectId, ObjectId)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ba8e52a0-97fd-ffc9-ebba-f84567ea8ef5.htm) | Creates a ProfileView from the specified alignment. |
|  | [Create(ObjectId, Point3d, String, ObjectId, StackedProfileViewsCreationOptions)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/9fab5a9b-0c73-d737-bb20-00037cd09b14.htm) | Creates stacked ProfileViews from the specified alignment. |
|  | [Create(ObjectId, Point3d, String, ObjectId, ObjectId, SplitProfileViewCreationOptions)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5dff3a48-d9f6-85ec-9017-144835d78107.htm) | Creates a split ProfileView from the specified alignment. |
|  | [Create(ObjectId, Point3d, String, ObjectId, StackedProfileViewsCreationOptions, SplitProfileViewCreationOptions)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/68879e9c-0ab7-684a-de25-c546e5118881.htm) | Creates stacked split ProfileViews from the specified alignment. |
|  | [CreateMultiple(ObjectId, Point3d, MultipleProfileViewsCreationOptions)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0d8b77b0-89d8-586a-93c0-f400166488a2.htm) | Creates multiple ProfileViews from the alignment with the default ProfileViewStyle and ProfileViewBandSet. |
|  | [CreateMultiple(ObjectId, Point3d, StackedProfileViewsCreationOptions, MultipleProfileViewsCreationOptions)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0443673b-48bf-25cd-c08b-8a447b7fd8a3.htm) | Creates multiple stacked ProfileViews for an alignment with the default ProfileViewBandSet. |
|  | [CreateMultiple(ObjectId, Point3d, MultipleProfileViewsCreationOptions, SplitProfileViewCreationOptions, ProfileViewDatumType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a0466f9a-a4d4-b41c-3a96-945cd957654f.htm) | Creates multiple split ProfileViews from the alignment with the default ProfileViewStyle and ProfileViewBandSet. |
|  | [CreateMultiple(ObjectId, Point3d, StackedProfileViewsCreationOptions, MultipleProfileViewsCreationOptions, SplitProfileViewCreationOptions, ProfileViewDatumType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e7e1a066-2879-8e6b-b759-540531a9e6cb.htm) | Creates multiple stacked split ProfileViews for an alignment with the default ProfileViewBandSet. |
|  | [CreateMultiple(ObjectId, Point3d, String, ObjectId, ObjectId, MultipleProfileViewsCreationOptions)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/57b61193-55fc-15db-350b-d001ef813499.htm) | Creates multiple ProfileViews from the alignment with the specified ProfileViewStyle and ProfileViewBandSet. |
|  | [CreateMultiple(ObjectId, Point3d, String, ObjectId, StackedProfileViewsCreationOptions, MultipleProfileViewsCreationOptions)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3f751cfb-5f9d-b187-ec06-76913f7cb50b.htm) | Creates multiple stacked ProfileViews for an alignment. |
|  | [CreateMultiple(ObjectId, Point3d, String, ObjectId, ObjectId, MultipleProfileViewsCreationOptions, SplitProfileViewCreationOptions, ProfileViewDatumType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c6369e86-c1fe-5452-762e-09429dfd7e75.htm) | Creates multiple split ProfileViews from an alignment with the specified ProfileViewStyle and ProfileViewBandSet. |
|  | [CreateMultiple(ObjectId, Point3d, String, ObjectId, StackedProfileViewsCreationOptions, MultipleProfileViewsCreationOptions, SplitProfileViewCreationOptions, ProfileViewDatumType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0d24d143-86dc-eece-aaf3-33cef3050098.htm) | Creates multiple stacked split ProfileViews for an alignment. |
|  | [FindStationAndElevationAtXY](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2dae4508-c78b-883f-c695-d6e424635a60.htm) | Finds the station and elevation values at the given X,Y coordinate. |
|  | [FindXYAtStationAndElevation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b496edf6-6f68-1430-a50c-85e93c02635e.htm) | Finds the X,Y coordinate for the given station and elevation. |
|  | [GetAvailablePipeProfileLabelIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2fe92e26-8097-446d-23cb-0dff768b0749.htm) | Gets an ObjectIdCollection of the PipeProfileLabels. |
|  | [GetAvailableSpanningPipeProfileLabelIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/171c1fb9-6aaa-a992-f4d0-cb7c4e951220.htm) | Gets an ObjectIdCollection of the SpanningPipeProfileLabels. |
|  | [GetAvailableStructureProfileLabelIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0f750ea2-704a-1cb5-4d7f-6675bcc4cf7f.htm) | Gets an ObjectIdCollection of the StructureProfileLabels. |
|  | [GetLabelIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0c471d66-78d9-1c22-fd7f-012927f0b77e.htm) | **Obsolete.**  Gets the ObjectIdCollection of the ProfileView's labels. |
|  | [GetPressureNetworkPartsInGraph](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8cd967f8-ec32-d496-827e-9ea8c8880ff8.htm) | Gets an ObjectIdCollection of the PressureNetworkParts in graph. |
|  | [GetProfileViewLabelIds](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8da2d85c-9a2f-0602-1c07-f02d2d5b18d9.htm) | Gets an ObjectIdCollection of the ProfileView's labels. |
|  | [GetReferenceInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e00188ee-9ed6-8663-c7f5-cbc64fdc2399.htm) | For Data Shortcut reference entity (IsReferenceObject == true), gets the entity's reference information.  (Inherited from [Entity](Entity.md)) |

## Extension Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetPressureAppurtenanceOverrides](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/015d211d-4658-3cf6-06cc-fc92fa19ea77.htm) | Gets the override data collection of the appurtenances projected in the profile view.  (Defined by [ProfileViewPressurePipesExtension](ProfileViewPressurePipesExtension.md)) |
|  | [GetPressureFittingOverrides](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a7d6024d-3e7a-abe9-16f2-98c4a284d186.htm) | Gets the override data collection of the fittings projected in the profile view.  (Defined by [ProfileViewPressurePipesExtension](ProfileViewPressurePipesExtension.md)) |
|  | [GetPressurePipeOverrides](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5729909f-9302-ac20-523d-7af063898df9.htm) | Gets the override data collection of the pressure pipes projected in the profile view.  (Defined by [ProfileViewPressurePipesExtension](ProfileViewPressurePipesExtension.md)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
